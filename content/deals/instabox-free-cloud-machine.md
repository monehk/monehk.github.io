---
title: '[全球]InstaBox免费云电脑：4vCPU/8GiB，预装Claude Code与Codex，免绑卡'
url: instabox-free-cloud-machine
category: cloud
link: https://instabox.sh/pricing
domain: instabox.sh
brand: InstaBox
value: 4 vCPU / 8 GiB（$0/月）
value_num: 0
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 免费 1 台 4 vCPU / 8 GiB 云电脑，预装 Claude Code 与 Codex，GitHub 登录即可开，闲置自动暂停不计费
regions: '[全球] 机器开在美国机房；免费版1台，闲置30分钟自动暂停、1秒内恢复'
kyc_level: none
start: ''
end: ''
conditions: 免费版1台机器、5个快照、100 GiB出网/月、闲置30分钟暂停、单次运行120分钟起；新建免费账号是否需绑卡官方未写明（API有cardMissing状态，待核实）；机器只在美国。
steps:
- 用 GitHub 或 Google 登录 instabox.sh，在控制台按模板创建一台免费机器
- 进入机器桌面或用 npx instabox@latest sh 连上 CLI
- 在机器里跑 Claude Code / Codex（用你自己的模型 Key），任务结束让它自动暂停
risk: 免费机器闲置即暂停，不能当常驻服务器；机器里存着 GitHub / Claude / Codex 登录态，做快照会一并带走；只有美国节点，国内直连延迟偏高。
source_url: https://instabox.sh/
source: 访客投稿（Gmail 2026-11-19 19:49）+ InstaBox 官方定价页与文档（2026-11-19 核验）
last_verified: '2026-11-19'
verified: true
draft: false
title_en: '[Global] InstaBox free cloud computer: 4 vCPU / 8GiB with Claude Code and Codex preinstalled, no card'
value_en: 4 vCPU / 8 GiB ($0/month)
highlight_en: One Firecracker microVM per agent, Debian 13 with a desktop and Chromium, pausing after 30 idle minutes and resuming in under a second at $0.
regions_en: '[Global] Machines run in US datacentres; one free machine that pauses after 30 idle minutes and resumes in a second'
conditions_en: Free means one machine, five snapshots, 100 GiB of egress a month, a 30-minute idle pause and 120-minute sessions; whether a new free account needs a card is unstated (the API has a cardMissing state, unverified); machines are US-only.
risk_en: It pauses when idle, so it is not a always-on server. GitHub, Claude and Codex logins live inside the machine and travel into snapshots. US-only nodes mean high latency from Asia.
body_en: 'Each AI agent gets its own cloud Linux machine: a Firecracker microVM on Debian 13 with 4 vCPU, 8 GiB of RAM, a 16 GiB root disk and a 20 GiB persistent disk at /data, preinstalled with Chromium, a desktop, Docker, Node.js, Python, Go, Rust and the Claude Code, Codex and OpenCode agents, with login state in /data/home that travels between machines. Free costs $0 for one machine, five snapshots and 100 GiB of egress a month, pausing after 30 idle minutes with state kept and nothing billed, running up to 120 minutes at a time extended to 480 with use; InstaBox says free machines have no uptime cap and simply pause when off, designed for bursty agent work. Sign in with GitHub or Google, run npx instabox@latest sh for the CLI, or create machines in the web console, and free machines start only from the agent-browser, android, omarchy and ci templates.'
steps_en:
- Sign in at instabox.sh with GitHub or Google and create a free machine from a template
- Open the machine desktop, or connect with npx instabox@latest sh
- Run Claude Code / Codex with your own model keys; let it pause when the task ends
source_en: Visitor submission (Gmail 2026-11-19 19:49) + InstaBox official pricing page and docs (checked 2026-11-19)
---
给每个AI智能体一台独立云端Linux机器：Firecracker microVM、Debian 13，默认4 vCPU/8 GiB、16 GiB根盘加20 GiB持久盘（挂/data），预装Chromium、桌面环境、Docker、Node.js、Python、Go、Rust以及Claude Code、Codex、OpenCode三套编码智能体，登录信息存在/data/home可跨机器带走。免费档$0：1台机器、5个快照、每月100 GiB出网，闲置30分钟自动暂停（状态保留、不计费），单次运行最长120分钟并按使用逐步放宽到480分钟；官方明确免费机器无使用时长上限，关掉就暂停，为突发式智能体任务设计。开通只要GitHub或Google账号，npx instabox@latest sh一条命令装CLI并起机器，也可在网页控制台建机器。免费档只能从agent-browser、android、omarchy、ci四个模板创建。
