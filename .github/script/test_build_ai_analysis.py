import json
import unittest
from datetime import datetime
from types import SimpleNamespace
from unittest.mock import Mock, patch

from google.genai import types

import search_tools

with patch.object(search_tools, "load_env_file"):
    import build_ai_analysis as analysis


REPORT = (
    "# Analysis\n\n"
    "**Market outlook** based on the available sources.\n\n"
    "Revenue rose 12%, but future results remain uncertain. "
    "Review earnings guidance and valuation before investing."
)


def response_with_parts(*parts, finish_reason=None):
    return types.GenerateContentResponse(candidates=[
        types.Candidate(
            content=types.Content(role="model", parts=list(parts)),
            finish_reason=finish_reason,
        ),
    ])


def search_call(query="latest earnings"):
    return types.Part.from_function_call(name="web_search", args={"query": query})


class ExtractTextTests(unittest.TestCase):
    def test_function_call_only_returns_empty_text_and_warning(self):
        with self.assertLogs(level="WARNING") as logs:
            text = analysis._extract_text_from_response(response_with_parts(search_call()))
        self.assertEqual(text, "")
        self.assertIn("function_call instead of text", "\n".join(logs.output))

    def test_thought_and_non_text_parts_are_not_report_text(self):
        response = response_with_parts(
            types.Part(text="Private reasoning", thought=True),
            search_call(),
            types.Part.from_text(text="# Analysis\n"),
            types.Part.from_text(text="Final report"),
        )
        self.assertEqual(analysis._extract_text_from_response(response), "# Analysis\nFinal report")

    def test_thought_only_returns_empty_text(self):
        with self.assertLogs(level="WARNING"):
            text = analysis._extract_text_from_response(
                response_with_parts(types.Part(text="Private reasoning", thought=True))
            )
        self.assertEqual(text, "")

    def test_legacy_text_shapes_remain_supported(self):
        for response in (REPORT, {"text": REPORT}, SimpleNamespace(output=[REPORT])):
            with self.subTest(response=response):
                self.assertEqual(analysis._extract_text_from_response(response), REPORT)

    def test_non_text_objects_are_not_stringified(self):
        for response in ({"function_call": {"name": "web_search"}},
                         SimpleNamespace(output=[SimpleNamespace(content="not text")]),
                         SimpleNamespace(content="not text")):
            with self.subTest(response=response):
                self.assertEqual(analysis._extract_text_from_response(response), "")

class SearchModeTests(unittest.TestCase):
    def test_cli_search_mode_defaults_to_model_settings(self):
        with patch.object(analysis.sys, "argv", ["build_ai_analysis.py"]):
            self.assertIsNone(analysis.parse_args().search_mode)

    def test_watch_list_cli_accepts_no_search(self):
        with patch.object(analysis.sys, "argv", [
            "build_ai_analysis.py", "--stock-list", "watch_stock_list",
            "--update-threshold-days", "30", "--search-mode", "none",
        ]):
            args = analysis.parse_args()
        self.assertEqual(args.search_mode, "none")
        self.assertEqual(args.stock_list, "watch_stock_list")
        self.assertEqual(args.update_threshold_days, 30)

    def test_max_stock_tasks_cli_defaults_to_unlimited(self):
        with patch.object(analysis.sys, "argv", ["build_ai_analysis.py"]):
            self.assertIsNone(analysis.parse_args().max_stock_tasks)

    def test_hold_list_cli_accepts_max_stock_tasks(self):
        with patch.object(analysis.sys, "argv", [
            "build_ai_analysis.py", "--update-threshold-days", "7", "--max-stock-tasks", "30",
        ]):
            args = analysis.parse_args()
        self.assertEqual(args.max_stock_tasks, 30)

    def test_max_stock_tasks_rejects_non_positive_and_non_integer_values(self):
        for value in ("0", "-1", "abc"):
            with self.subTest(value=value), \
                    patch.object(analysis.sys, "argv", ["build_ai_analysis.py", "--max-stock-tasks", value]), \
                    patch("sys.stderr"), self.assertRaises(SystemExit) as error:
                analysis.parse_args()
            self.assertEqual(error.exception.code, 2)

    def test_none_disables_tools_for_every_model(self):
        service = Mock()
        for config in analysis.MODEL_LIST.values():
            with self.subTest(config=config):
                self.assertEqual(
                    analysis.resolve_tools_for_model(config, service, search_mode="none"),
                    ("none", [], None),
                )
        service.has_available_provider.assert_not_called()

    def test_default_preserves_external_and_google_tools(self):
        service = Mock()
        service.has_available_provider.return_value = True
        for mode in ("external", "google"):
            with self.subTest(mode=mode):
                resolved_mode, tools, _ = analysis.resolve_tools_for_model(
                    {"search_mode": mode}, service
                )
                self.assertEqual(resolved_mode, mode)
                self.assertTrue(tools)

    def test_explicit_search_modes_override_model_settings(self):
        service = Mock()
        service.has_available_provider.return_value = True
        for mode in ("external", "google"):
            with self.subTest(mode=mode):
                resolved_mode, tools, _ = analysis.resolve_tools_for_model(
                    {"search_mode": "none"}, service, search_mode=mode
                )
                self.assertEqual(resolved_mode, mode)
                self.assertTrue(tools)


class StockTaskLimitTests(unittest.TestCase):
    def setUp(self):
        self.symbols = [f"STOCK{i:02}" for i in range(20)]
        self.prompts = {"first": "first prompt", "second": "second prompt"}

    def test_limit_is_30_stock_prompt_pairs_not_30_stocks(self):
        tasks, eligible = analysis._build_stock_tasks(self.symbols, self.prompts, {}, 7, 30)
        self.assertEqual(eligible, 40)
        self.assertEqual(len(tasks), 30)
        self.assertEqual(len({task["symbol"] for task in tasks}), 20)
        self.assertEqual([task["prompt_key"] for task in tasks].count("first"), 20)
        self.assertEqual([task["prompt_key"] for task in tasks].count("second"), 10)

    def test_completed_pairs_are_skipped_next_run_not_entire_stocks(self):
        first, _ = analysis._build_stock_tasks(self.symbols, self.prompts, {}, 7, 30)
        stat = {}
        for task in first:
            stat.setdefault(task["prompt_key"], {})[task["symbol"]] = {
                "last_update_time": datetime.now().isoformat(),
            }
        remaining, eligible = analysis._build_stock_tasks(self.symbols, self.prompts, stat, 7, 30)
        self.assertEqual(eligible, 10)
        self.assertEqual([(t["prompt_key"], t["symbol"]) for t in remaining],
                         [("second", symbol) for symbol in self.symbols[10:]])

    def test_oldest_tasks_first_and_unlimited_preserves_all(self):
        stat = {
            "first": {
                "STOCK00": {"last_update_time": "2000-01-02T00:00:00"},
                "STOCK01": {"last_update_time": "2000-01-01T00:00:00"},
            },
        }
        tasks, eligible = analysis._build_stock_tasks(self.symbols[:2], {"first": "prompt"}, stat, 7, 1)
        self.assertEqual(eligible, 2)
        self.assertEqual([task["symbol"] for task in tasks], ["STOCK01"])
        tasks, eligible = analysis._build_stock_tasks(self.symbols[:2], {"first": "prompt"}, stat, 7, None)
        self.assertEqual(eligible, 2)
        self.assertEqual([task["symbol"] for task in tasks], ["STOCK01", "STOCK00"])


class FinalSynthesisTests(unittest.TestCase):
    def setUp(self):
        self.search_service = Mock()
        self.search_result = {
            "query": "latest earnings",
            "providers_used": ["tavily", "exa"],
            "results": [{
                "title": "Latest earnings",
                "url": "https://example.com/earnings",
                "published_date": "2026-12-20",
                "snippet": "Revenue rose 12%.",
            }],
        }
        self.search_service.search.return_value = self.search_result
        self.tools = [search_tools.build_web_search_tool()]

    def run_analysis(self, responses, *, search_mode="external", max_retries=3, max_search_calls=1):
        client = SimpleNamespace(models=SimpleNamespace(
            generate_content=lambda model, contents, config: None,
        ))
        with patch.object(analysis, "get_client", return_value=client), \
                patch.object(analysis, "get_api_params", return_value={"temperature": 0.2}), \
                patch.object(analysis, "_get_env_int", side_effect=lambda name, default: {
                    "EXTERNAL_SEARCH_MAX_CALLS": max_search_calls,
                    "EXTERNAL_SEARCH_MAX_ROUNDS": 2,
                }.get(name, default)), \
                patch.object(analysis, "_call_round_with_retry", side_effect=responses) as calls, \
                patch.object(analysis.time, "sleep"):
            result = analysis.call_gemini_api(
                "Original report requirements", "unused", "test-model", self.tools,
                max_retries=max_retries, search_mode=search_mode,
                search_service=self.search_service,
                system_instruction="Use web_search proactively.",
            )
        return result, calls

    def assert_plain_synthesis(self, call):
        prompt, config = call.args[3:5]
        self.assertIsInstance(prompt, str)
        self.assertIn("Original report requirements", prompt)
        for key in ("tools", "tool_config", "automatic_function_calling"):
            self.assertNotIn(key, config)
        self.assertNotIn("Use web_search proactively", config["system_instruction"])
        self.assertEqual(config["temperature"], 0.2)
        self.assertIn("http_options", config)
        references = prompt.split("<search_references>\n", 1)[1].split("\n</search_references>", 1)[0]
        return json.loads(references)

    def test_ignored_none_recovers_without_repeating_search(self):
        result, calls = self.run_analysis([
            response_with_parts(search_call(), search_call("over budget")),
            response_with_parts(search_call("ignored NONE")),
            response_with_parts(types.Part.from_text(text=REPORT)),
        ])
        self.assertEqual(result, REPORT)
        self.assertEqual(calls.call_count, 3)
        self.search_service.search.assert_called_once()
        references = self.assert_plain_synthesis(calls.call_args_list[2])
        self.assertEqual(references, [self.search_result])
        self.assertNotIn("budget exhausted", calls.call_args_list[2].args[3])

    def test_normal_report_does_not_trigger_plain_synthesis(self):
        result, calls = self.run_analysis([
            response_with_parts(search_call()),
            response_with_parts(types.Part.from_text(text=REPORT)),
        ])
        self.assertEqual(result, REPORT)
        self.assertEqual(calls.call_count, 2)
        self.assertIsInstance(calls.call_args.args[3], list)
        self.assertIn("tools", calls.call_args.args[4])
        self.search_service.search.assert_called_once()

    def test_search_results_from_every_round_are_preserved(self):
        second_result = {**self.search_result, "query": "valuation"}
        self.search_service.search.side_effect = [self.search_result, second_result]
        result, calls = self.run_analysis([
            response_with_parts(search_call()),
            response_with_parts(search_call("valuation")),
            response_with_parts(search_call()),
            response_with_parts(types.Part.from_text(text=REPORT)),
        ], max_search_calls=2)
        self.assertEqual(result, REPORT)
        self.assertEqual(self.assert_plain_synthesis(calls.call_args),
                         [self.search_result, second_result])
        self.assertEqual(self.search_service.search.call_count, 2)

    def test_expanded_query_results_are_preserved(self):
        result, calls = self.run_analysis([
            response_with_parts(search_call(["earnings", "valuation"])),
            response_with_parts(search_call()),
            response_with_parts(types.Part.from_text(text=REPORT)),
        ], max_search_calls=2)
        self.assertEqual(result, REPORT)
        references = self.assert_plain_synthesis(calls.call_args)
        self.assertEqual(references[0]["queries"], ["earnings", "valuation"])
        self.assertEqual(references[0]["results"], self.search_result["results"] * 2)
        self.assertEqual(self.search_service.search.call_count, 2)

    def test_all_final_retries_remain_plain_text(self):
        result, calls = self.run_analysis([
            response_with_parts(search_call()),
            response_with_parts(search_call()),
            response_with_parts(search_call()),
            response_with_parts(types.Part.from_text(text=REPORT)),
        ])
        self.assertEqual(result, REPORT)
        for call in calls.call_args_list[2:]:
            self.assertEqual(self.assert_plain_synthesis(call), [self.search_result])
        self.search_service.search.assert_called_once()

    def test_truncated_response_uses_plain_synthesis(self):
        result, calls = self.run_analysis([
            response_with_parts(search_call()),
            response_with_parts(types.Part.from_text(text=REPORT), finish_reason="MAX_TOKENS"),
            response_with_parts(types.Part.from_text(text=REPORT)),
        ])
        self.assertEqual(result, REPORT)
        self.assertEqual(self.assert_plain_synthesis(calls.call_args), [self.search_result])

    def test_empty_search_and_provider_error_are_preserved(self):
        self.search_result.update(results=[], error="No active search providers")
        result, calls = self.run_analysis([
            response_with_parts(search_call()),
            response_with_parts(search_call()),
            response_with_parts(types.Part.from_text(text=REPORT)),
        ])
        self.assertEqual(result, REPORT)
        self.assertEqual(self.assert_plain_synthesis(calls.call_args), [self.search_result])

    def test_invalid_response_before_any_search_can_recover(self):
        result, calls = self.run_analysis([
            response_with_parts(types.Part.from_text(text='{"not": "markdown"}')),
            response_with_parts(types.Part.from_text(text=REPORT)),
        ])
        self.assertEqual(result, REPORT)
        self.assertEqual(self.assert_plain_synthesis(calls.call_args), [])
        self.search_service.search.assert_not_called()

    def test_exhausted_validation_still_fails_explicitly(self):
        with self.assertLogs(level="ERROR") as logs:
            result, calls = self.run_analysis([
                response_with_parts(search_call()),
                response_with_parts(search_call()),
                response_with_parts(search_call()),
            ], max_retries=2)
        self.assertIsNone(result)
        self.assertEqual(calls.call_count, 3)
        self.assertIn("Invalid markdown response after 2 retries", "\n".join(logs.output))
        self.search_service.search.assert_called_once()

    def test_non_external_mode_remains_unchanged(self):
        result, calls = self.run_analysis([
            response_with_parts(types.Part.from_text(text=REPORT)),
        ], search_mode="google")
        self.assertEqual(result, REPORT)
        self.assertEqual(calls.call_count, 1)
        self.assertEqual(calls.call_args.args[3], "Original report requirements")
        self.assertEqual(calls.call_args.args[4]["tools"], self.tools)
        self.search_service.search.assert_not_called()


if __name__ == "__main__":
    unittest.main()
