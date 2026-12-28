# zmcx16's website

![Build Badge](https://github.com/zmcx16/zmcx16.github.io/workflows/UpdateWebsite/badge.svg)
![Build Badge](https://github.com/zmcx16/zmcx16.github.io/workflows/BuildPluginPage/badge.svg)
![Build Badge](https://github.com/zmcx16/zmcx16.github.io/workflows/GetEarningsData/badge.svg)

Introduce zmcx16's side projects, hobbies and practice for front-end development skill.

# Demo

![image](https://github.com/zmcx16/zmcx16.github.io/blob/master/demo/demo1.png)


# AI analysis

Use `--search-mode none` to disable search tools for all selected models.
`--search-mode google` and `--search-mode external` explicitly select a search
provider mode; omitting the option preserves per-model settings. The workflow
disables search only for watch-list analysis.

Pass `--max-stock-tasks 30` in stock mode to select at most 30 pending
stock/prompt analysis tasks in one run, ordered by oldest update first. Each
stock/prompt pair counts separately, so a stock may have prompts deferred to a
later run. Successfully updated tasks are skipped until their update threshold
expires; failed tasks remain eligible. The limit does not cap API calls or retries.
The workflow applies this limit to hold-list analysis only.

In external-search mode, valid final Markdown responses keep the normal tool-round
flow. If the final response is invalid, contains only function calls, or is
truncated, synthesis retries use the original prompt and collected search data as
plain text, without tools or function-call history. Source fields and search errors
are preserved; retries do not repeat searches. Model switching and retry limits
are unchanged, and synthesis can still fail if the model returns invalid output.

Run the offline regression tests (no API calls or search credits required):

```powershell
python -m unittest discover -s .github\script -p test_build_ai_analysis.py -v
```

# Reference
  *  Template from yelp.github.io (https://github.com/Yelp/yelp.github.io) - Apache License, Version 2.0
  *  VincentGarreau, mmacheerpuppy / ParticlesJS (https://github.com/VincentGarreau/particles.js/) - MIT License
  *  Loktar / Scrolling Terrain and Shooting Stars (https://codepen.io/loktar00/pen/uEJKl) - MIT License
  *  onionnet / Untitled (https://codepen.io/onionnet/pen/ppLPNy) - MIT License

# Reference (Live2D)
  *  galnetwen / Live2D (https://github.com/galnetwen/Live2D)
  *  stevenjoezhang / live2d-widget (https://github.com/stevenjoezhang/live2d-widget) GPL-3.0
  *  xiazeyu / live2d-widget.js (https://github.com/xiazeyu/live2d-widget.js) AGPL-3.0
  *  给博客添加能动的看板娘(Live2D)-模型格式v3转v2 (https://imjad.cn/archives/lab/add-dynamic-poster-girl-with-live2d-to-your-blog-03/comment-page-1?replyTo=9811)
