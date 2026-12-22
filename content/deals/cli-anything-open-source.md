---
title: '[全球]CLI-Anything开源：把任意软件包成AI智能体可用的CLI（Apache-2.0，6.5万星）'
url: cli-anything-open-source
category: software
link: https://github.com/HKUDS/CLI-Anything
domain: github.com
brand: CLI-Anything
value: 开源免费（GitHub 6.5万星）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 港大HKUDS出品：为CAD、3D、Office等软件生成命令行封装，Claude Code/Codex等智能体可直接调用；CLI-Hub一条命令装，Apache-2.0
regions: '[全球] GitHub公开仓库，无地区限制'
kyc_level: none
start: ''
end: ''
conditions: 需Python与pip环境；部分harness依赖对应软件本体或授权；纯本地工具，不提供算力或云额度。
steps:
- git clone 或 pip install cli-anything-hub
- 用 cli-hub 搜索目标软件，安装对应 harness
- 把生成的CLI路径加进Claude Code/Codex配置
- 按仓库示例让智能体调用并检查产出
risk: 迭代很快、issue多，接口与harness可能变动；CLI-Hub里的第三方harness未逐一审计，运行前先看代码；部分软件需正版授权才能跑。
source_url: https://github.com/HKUDS/CLI-Anything
source: GitHub仓库实读（2026-11-26：Apache-2.0、65,564星、5,957 fork、312 open issues、建库2026-03-08）+ GitHub Trending当日榜（1,094 stars today）
last_verified: '2026-11-26'
verified: true
draft: false
title_en: '[Global] CLI-Anything (open source): turn any software into a CLI your AI agent can drive (Apache-2.0, 65k stars)'
value_en: Free and open source (65k GitHub stars)
highlight_en: 'From HKUDS: generates command-line harnesses for CAD, 3D, Office and other software so Claude Code or Codex can call them; install via CLI-Hub, Apache-2.0 licensed'
regions_en: '[Global] Public GitHub repository, no regional limits'
conditions_en: Needs Python and pip; some harnesses require the host application or its licence; it is a local tool with no cloud credits or compute.
risk_en: It moves fast with many open issues, so interfaces and harnesses can change; third-party harnesses in CLI-Hub are not individually audited, so read the code before running it; some applications need a valid licence to work.
body_en: CLI-Anything, maintained by HKUDS, turns desktop software into command-line interfaces that agents such as Claude Code and Codex can call directly. The repository ships harnesses for individual applications plus a unified entry point, CLI-Hub (pip install cli-anything-hub, then cli-hub install). It is Apache-2.0 licensed, created in March 2026, and now has 65k stars and 312 open issues with active community contributions. You can also write your own harness and open a PR, which is reviewed and added to the hub.
steps_en:
- Clone the repository or pip install cli-anything-hub
- Use cli-hub to search for the target software and install its harness
- Add the generated CLI to your Claude Code or Codex configuration
- Run the examples in the repository and check the output
source_en: GitHub repository read on 26 Nov 2026 (Apache-2.0, 65,564 stars, 5,957 forks, 312 open issues, created 2026-03-08) + GitHub Trending of the day (1,094 stars today)
---
CLI-Anything由HKUDS维护，目标是把各种桌面软件改造成命令行接口，让Claude Code、Codex一类智能体直接调用：仓库提供各软件的harness，另有统一入口CLI-Hub（pip install cli-anything-hub，再cli-hub install）。Apache-2.0许可，2026-03建库，现6.5万星、312个开放issue，社区贡献活跃；也支持自己写harness提PR，合并后进Hub。适合想把本地软件接进智能体工作流的人。
