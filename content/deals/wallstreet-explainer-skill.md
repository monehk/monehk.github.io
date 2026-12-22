---
title: '[全球]wallstreet-explainer：一句话生成财经解说短片，横竖屏/真人口播（MIT）'
url: wallstreet-explainer-skill
category: software
link: https://github.com/HeyChengC/wallstreet-explainer
domain: github.com
brand: wallstreet-explainer
value: 免费（MIT 开源）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 给选题或一段口播，AI 自动写脚本、找素材、截新闻、配音、剪辑与混音，出 16:9 或 9:16 成片；四种模式，1,461 Stars，MIT 协议
regions: '[全球] 本机安装，Claude Code／Codex 驱动；需 Python 3.10+、Node 18+、ffmpeg'
kyc_level: none
identity_requirement: none
residency_requirement: none
phone_requirement: none
funding_requirement: none
platform_requirement:
- desktop
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 本机装 Claude Code 或 Codex；需要 Python 3.10+、Node.js 18+ 与加入 PATH 的 ffmpeg；装法是把仓库 clone 到 ~/.claude/skills/；配音、生图等外部服务可能另需 API Key。
steps:
- git clone 到 ~/.claude/skills/wallstreet-explainer
- pip install -r requirements.txt 并 npm install
- 在 Claude Code／Codex 里给选题或口播视频，说清横屏／竖屏、真人／不露脸
- 出片前跑 render.mjs --check，按提示改完再渲染
risk: 依赖本机 ffmpeg 与 Node／Python 环境，新手配置有门槛；自动抓取的新闻截图与实拍有版权风险，商用要自己核；配音、生图等外部服务可能收费；成片质量取决于模型与素材，仍需人工审片。
source: GitHub HeyChengC/wallstreet-explainer
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] wallstreet-explainer: turn one prompt into a finance explainer video (MIT)'
value_en: Free (MIT)
highlight_en: Give it a topic or a talking-head clip and the AI writes the script, finds footage, grabs news screenshots, voices, cuts and mixes a 16:9 or 9:16 video. Four modes, 1,461 stars, MIT.
regions_en: '[Global] Runs locally with Claude Code or Codex; needs Python 3.10+, Node 18+ and ffmpeg'
conditions_en: Claude Code or Codex installed locally; Python 3.10+, Node.js 18+ and ffmpeg on PATH; install by cloning into ~/.claude/skills/; voice and image services may need their own API keys.
risk_en: It depends on a local ffmpeg, Node and Python setup, which is a hurdle for beginners. Automatically grabbed news screenshots and footage carry copyright risk, so check before commercial use. Voice and image services may charge. Output quality depends on the model and footage and still needs human review.
body_en: 'Version 2.7.1, still updated on 2 Dec 2026, with 1,461 stars and 239 forks under the MIT license. Four modes combine aspect ratio and presenter style: horizontal 16:9 and vertical 9:16, each with a talking-head or a no-face version. The AI writes the script, finds footage on video sites, screenshots news pages, highlights key sentences, explains numbers with big type, bars and charts, then voices, renders and mixes; before rendering, render.mjs --check reports bad parameters, monotonous shots and timeline mismatches. The vertical build ships 20 vpro graphic components.'
steps_en:
- git clone the repo into ~/.claude/skills/wallstreet-explainer
- Run pip install -r requirements.txt and npm install
- In Claude Code or Codex, give a topic or a talking-head video and specify horizontal or vertical, presenter or no-face
- Run render.mjs --check before rendering and fix what it reports
source_en: GitHub HeyChengC/wallstreet-explainer
---
v2.7.1，2026-12-02 仍在更新，1,461 Stars、239 forks，MIT 协议。四种模式按画幅与是否真人口播组合：横屏 16:9 与竖屏 9:16，各有真人口播与无人出镜版。流程是 AI 写文案、去视频网站找素材、截新闻网页、把关键句刷黄、用大字／柱子／图表讲数字，再配音、渲染、混音；出片前 render.mjs --check 会检查参数、镜头单调与时间线。竖屏版带 20 个 vpro 图形组件。
