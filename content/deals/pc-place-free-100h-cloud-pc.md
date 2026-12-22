---
title: '[全球]PC Place免费云电脑：每月100运行小时、1GB内存（免绑卡，GitHub登录）'
url: pc-place-free-100h-cloud-pc
category: ai
link: https://pc.place/free
domain: pc.place
brand: PC Place
value: 每月 100 运行小时云主机（1GB 内存 / 10GB 磁盘）
value_num: 20
cost: 真正免费
value_tier: mid
utility: true
backlogged: false
highlight: GitHub 登录就有一台真 Linux 云电脑：1GB 内存、10GB 磁盘、root + SSH + 桌面，每月 100 运行小时；闲置 15 分钟自动休眠但保留内存，睡时不扣小时，可用 E2B/Daytona/Vercel/Modal 的 SDK 当沙箱
regions: '[全球] GitHub 账号登录即可，无需付款信息'
kyc_level: none
start: ''
end: ''
conditions: 每月 100 运行小时，按分钟计，只在运行时扣，每月 1 日 UTC 重置；一人一台；GitHub 登录；闲置 15 分钟自动休眠（内存保留，重连通常 1 秒内唤醒）；名额满了要排队；要常开或更大规格得加卡（1GB 档 $2/月起）。
steps:
- 打开 pc.place/free，用 GitHub 账号登录（不需要付款方式）
- 系统当场建好一台 PC，名字与 API token 只显示一次，先保存好
- 用 SSH（pc@<名字>.on.pc.place）、浏览器桌面，或 API / pc CLI / MCP 接入；也能用 E2B、Daytona、Vercel Sandbox、Modal 的 SDK
- 闲置 15 分钟自动休眠，睡时不扣小时，下次连上就醒
risk: 只有 1GB 内存，跑重型构建会吃紧；休眠期间不能接活，长任务要自己保活或改付费档；免费档一人一台，账号异常或长期不用可能被回收；官方页面没写 GitHub 账号需要满多少天，注册门槛以实际放行为准。
source_url: https://pc.place/free
source: PC Place 官方免费档页面实测（2026-12-21 核验：1 GB RAM / 10 GB disk / 100 running hours a month / no card / GitHub sign-in / 15 idle minutes 休眠 / 每月 1 日 UTC 重置）+ changelog 2026-12-20 上线记录
last_verified: '2026-12-21'
verified: true
draft: false
title_en: '[Global] PC Place free cloud PC: 100 running hours a month, 1 GB RAM, no card (GitHub sign-in)'
value_en: 100 running hours a month on a 1 GB RAM / 10 GB disk Linux PC
highlight_en: Sign in with GitHub and get a real Linux PC with root, SSH and a desktop, plus 100 running hours a month; it sleeps after 15 idle minutes with memory kept, costs nothing while asleep, and works as a sandbox through the E2B, Daytona, Vercel or Modal SDKs.
regions_en: '[Global] Sign in with a GitHub account; no payment details needed'
conditions_en: 100 running hours a month, billed by the minute and only while running, resetting on the 1st of each month (UTC). One PC per person, GitHub sign-in required. It sleeps after 15 idle minutes with memory kept and usually wakes in under a second. Queues apply when capacity is full, and staying always-on or going bigger needs a card (the 1 GB tier starts at $2 a month).
risk_en: With 1 GB of RAM, heavy builds will struggle. A sleeping PC takes no work, so long jobs need their own keep-alive or a paid tier. The free tier is one PC per person, and idle or flagged accounts may be reclaimed. The page does not state any minimum GitHub account age, so sign-up gating depends on actual capacity.
body_en: 'PC Place gives you a real Linux virtual machine of your own for nothing: 1 GB of RAM, 10 GB of disk, root access, SSH and a desktop with Chrome in the browser. Hours are billed by the minute and only while the machine runs, 100 of them a month, resetting on the 1st of each month UTC. After 15 idle minutes it sleeps with its memory kept and usually wakes in under a second, so a short daily session never runs out. Sign-in is through GitHub and no card is involved, one PC per person. It is reachable over SSH, the API, the pc CLI, MCP, or the E2B, Daytona, Vercel Sandbox and Modal SDKs, which makes it a usable sandbox for agents. Staying on all month or going bigger needs the paid tier, which starts at $2 a month for the same 1 GB machine.'
steps_en:
- Open pc.place/free and sign in with GitHub (no payment method needed)
- The PC is created on the spot; its name and API token are shown once, so save them
- Connect over SSH (pc@<name>.on.pc.place), through the browser desktop, or via the API, pc CLI, MCP, or the E2B, Daytona, Vercel Sandbox and Modal SDKs
- After 15 idle minutes it sleeps, using no hours, and wakes on the next connection
source_en: PC Place official free-tier page, checked 2026-12-21 (1 GB RAM, 10 GB disk, 100 running hours a month, no card, GitHub sign-in, 15-minute idle sleep, reset on the 1st of each month UTC) + changelog entry dated 2026-12-20
---
PC Place 免费给你一台自己的 Linux 虚拟机：1GB 内存、10GB 磁盘、root、SSH，还有能在浏览器里打开的桌面。小时按分钟计、只在运行时扣，每月 100 小时，每月 1 日 UTC 重置。闲置 15 分钟自动休眠并保留内存，下次连接通常 1 秒内唤醒，所以每天跑一小段根本用不完。登录用 GitHub，全程不要卡，一人一台。接法有 SSH、API、pc CLI、MCP，也能用 E2B、Daytona、Vercel Sandbox、Modal 的 SDK 当 agent 沙箱。要整月常开或换更大规格，就得走付费档，同样的 1GB 机器 $2/月起。
