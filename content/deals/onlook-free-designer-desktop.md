---
title: '[全球]Onlook（YC W25）开源agentic设计工具：桌面版免费'
url: onlook-free-designer-desktop
category: software
link: https://onlook.com/
domain: onlook.com
brand: Onlook
value: 免费开源（Apache-2.0），云端协作功能后续收费
value_num: 5
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 在设计画布上直接改真实代码库：Onlook 把画布盖在你的 repo 上，点中元素说一句「改成卡片布局」，它驱动机器上已有的 Claude Code 或 Codex 产出 git diff / PR，桌面版免费且开源
regions: '[全球] macOS/Windows/Linux桌面端；需自备Claude Code或Codex订阅'
kyc_level: none
start: '2026-11-19'
end: ''
conditions: 免费、开源，需自备可用的Claude Code或Codex订阅（不提供模型额度）；桌面端主打macOS/Windows（Linux未正式提供）；导入的仓库要有可运行的dev server才能起画布。
steps:
- 从 onlook.com 下载桌面应用（或从 github.com/onlook-dev/onlook 自行构建）
- 用 GitHub 或本地文件夹导入项目，让它建 worktree、起 dev server
- 在画布上点选元素下指令，agent 用你已有的 Claude Code / Codex 改代码
- 审 diff，满意就开 PR，不满意就丢弃
risk: 免费的是工具，模型额度吃你自己的订阅；早期产品，复杂仓库可能起不来 dev server；云协作、图片/矢量/字体生成等付费功能上线后，免费边界可能收窄。
source_url: https://news.ycombinator.com/item?id=50562320
source: Launch HN 帖（2026-11-19，创始人 D_R_Farrell）+ 官方 GitHub onlook-dev/onlook（Apache-2.0）
last_verified: '2026-11-20'
verified: true
draft: false
title_en: '[Global] Onlook (YC W25) open-source agentic design tool: free desktop app'
value_en: Free and open source (Apache-2.0); cloud collaboration to be paid later
highlight_en: 'Design on top of your real codebase: Onlook overlays a canvas on your repo, and clicking an element and saying ''make this a card layout'' drives the Claude Code or Codex you already run to produce a git diff or PR. The desktop app is free and open source.'
regions_en: '[Global] macOS, Windows and Linux desktop; you need your own Claude Code or Codex subscription'
conditions_en: Free and open source with your own working Claude Code or Codex subscription (no model credit is provided); desktop support is mainly macOS and Windows, with no official Linux build; an imported repo needs a runnable dev server for the canvas to start.
risk_en: The tool is free but model usage comes out of your own subscription. It is early software, so complex repos may fail to start. When cloud collaboration and image, vector or font generation ship as paid features, the free boundary may narrow.
body_en: Onlook (YC W25) launched on Hacker News on 19 November 2026, rebuilt as an agentic design tool and open sourced end to end under Apache-2.0. The Electron desktop app imports a GitHub repo or local folder, creates its own git worktree, starts a dev server and lets an agent install what is missing; you select elements on the canvas and give instructions, changes appear as git diffs for pushing as a PR or discarding, and one project can hold several worktrees at once. Onlook trains no models, running your existing Claude Code or Codex subscription and turning agent output into a typed event stream for the chat pane, with design-specific tools for laying out frames, generating variants and suggesting. The desktop editor is free and open source, with team cloud collaboration to be charged later.
steps_en:
- Download the desktop app from onlook.com, or build it from github.com/onlook-dev/onlook
- Import a project from GitHub or a local folder and let it create the worktree and start the dev server
- Select elements on the canvas and give instructions; the agent edits code through your own Claude Code or Codex
- Review the diff and open a PR or discard it
source_en: Launch HN thread (2026-11-19, founder D_R_Farrell) + official GitHub onlook-dev/onlook (Apache-2.0)
---
Onlook（YC W25）2026-11-19在Hacker News发布Launch HN，宣布重建为agentic设计工具并整栈开源（Apache-2.0）。桌面应用是Electron：导入GitHub repo或本地文件夹后，它自己建git worktree、起dev server、让agent补齐依赖；你在画布上点选元素并下指令，改动以git diff出现，可直接推成PR或丢弃；同一项目可并行开多个worktree。它不训练模型，而是运行你已有的Claude Code或Codex订阅，把agent输出统一成带类型的事件流渲染成右侧对话界面，另给agent一套设计专用工具（排布frame、生成多个版本、给建议）。官方说明桌面编辑器免费、开源，未来团队版云协作收费。
