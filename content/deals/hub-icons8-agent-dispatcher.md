---
title: '[全球]Hub：Icons8开源多路Claude Code/Codex调度器，Apache-2.0免费自托管'
url: hub-icons8-agent-dispatcher
category: software
link: https://github.com/icons8/hub
domain: github.com
brand: Hub (Icons8)
value: 免费（Apache-2.0，自带Claude/ChatGPT订阅即可）
value_num: 0
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 一条命令装在自己电脑或服务器上，浏览器或Telegram里说目标，协调器把活拆给多个agent，短任务各自在独立git worktree里跑完汇报；只把需要你拍板的问题推回来，软件本身不收钱
regions: '[全球] macOS 13.5+、Linux(glibc 2.28+)、Windows 10/11；默认只听 127.0.0.1:8787'
kyc_level: none
identity_requirement: none
funding_requirement: none
platform_requirement:
- macos
- linux
- windows
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 需自备Claude或ChatGPT订阅（Hub不给模型访问权）；一行安装适用于macOS 13.5+/Linux glibc 2.28+/Windows 10/11；页面默认无密码，同机其他用户可直接接管；会话以你的系统用户身份、bypassPermissions模式运行，无沙箱。
steps:
- 在要跑的机器上执行 curl -fsSL https://icons8.github.io/hub/install.sh | bash（Windows用 irm 的那一行）
- 打开 http://127.0.0.1:8787/ ，点 Sign in to Claude（或 Codex）完成登录
- 在设置里给本机每个hub加访问密码，需要远程再开Tailscale或Cloudflare Tunnel
- 在页面用大白话写目标，协调器自己分派；只在它推回决策时回一句
risk: 作者自标「实验性」：所有session以你的OS用户身份跑、不逐次询问权限，读到恶意文本可能被诱导执行命令；它不是沙箱，也不隔离会话；页面不设密码时同机任何用户都能操作、还能浏览整盘；建议放独立VM/容器、只挂需要的仓库、不存生产凭据。
source_url: https://github.com/icons8/hub
source: GitHub icons8/hub README（2026-11-28实读：Apache-2.0、一行安装、bypassPermissions且无沙箱、页面默认无密码、支持Claude Code与Codex；仓库2026-11-19创建、62 stars）+ Product Hunt 2026-11-28日榜第1（413票、169条评论）+ FollowAgents与agent-orchestrators目录收录（2026-11-23）
last_verified: '2026-11-28'
verified: true
draft: false
title_en: '[Global] Hub by Icons8: free open-source dispatcher for Claude Code and Codex (Apache-2.0, self-hosted)'
value_en: Free (Apache-2.0; runs on your own Claude or ChatGPT subscription)
highlight_en: One command installs it on your own machine or server; you state a goal in the browser or Telegram and a coordinator hands work to agents that each run in their own git worktree, bringing back only the decisions you need to make, at no charge
regions_en: '[Global] macOS 13.5+, Linux (glibc 2.28+), Windows 10/11; listens on 127.0.0.1:8787 by default'
conditions_en: You need your own Claude or ChatGPT subscription, since Hub does not give model access; the installer targets macOS 13.5+, Linux with glibc 2.28+ and Windows 10/11; the page has no password by default, so anyone else on the machine can take over; sessions run as your OS user in bypassPermissions mode with no sandbox.
risk_en: 'The authors label it experimental: every session runs as your OS user with permission prompts off, so a session talked into something by text it read can act; it is not a sandbox and does not isolate sessions; without a password anyone on the same machine can operate it and browse the whole disk; keep it in a VM or container with only the repositories it needs and no production credentials.'
body_en: 'Hub is an Apache-2.0 project from Icons8 that manages Claude Code or Codex sessions like workers: you talk to one coordinator session, which starts sessions, tracks progress and returns their questions and results. Executors each work in their own git worktree with their own tools and notes, and a session that dies restarts with its conversation. Installation is a single curl or irm line with no prerequisites and no admin rights (except Linux without git), after which you open 127.0.0.1:8787 and sign in to Claude or Codex; Telegram, voice and phone access are optional. Model usage runs through your existing subscription, and Hub itself charges nothing.'
steps_en:
- Run curl -fsSL https://icons8.github.io/hub/install.sh | bash (or the irm line on Windows)
- Open http://127.0.0.1:8787/ and sign in to Claude or Codex
- Set a password for every hub on the machine, and use Tailscale or a Cloudflare Tunnel only if you need remote access
- Write the goal in plain words on the page and answer only when the hub brings a decision back
source_en: 'GitHub icons8/hub README (read 2026-11-28: Apache-2.0, one-line install, bypassPermissions and no sandbox, no page password by default, Claude Code and Codex engines; repository created 2026-11-19, 62 stars) + Product Hunt front page 2026-11-28 (413 votes, 169 comments) + FollowAgents and agent-orchestrators listings (2026-11-23)'
brand_en: Hub (Icons8)
---
Hub由Icons8开源（Apache-2.0），把Claude Code或Codex的会话当工人管：你只跟一个协调会话说话，它启动对应session、跟踪进度、把问题与结果拎回来。执行者各在自己的git worktree里干活，权限、工具、笔记独立；会话崩溃会带着上下文重启。安装是一行curl/irm脚本，不用先装依赖、不需要管理员权限（Linux无git时例外），装完打开127.0.0.1:8787登录自己的Claude账号或Codex即可，Telegram、语音、电话接入按需开。模型用量走你自己的订阅，Hub本身不卖模型、不收费。
