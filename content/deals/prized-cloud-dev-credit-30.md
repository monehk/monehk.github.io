---
title: '[全球]Prized 新工作区送 $30 云开发机额度：免绑卡，可开 Nano～Small'
url: prized-cloud-dev-credit-30
category: cloud
link: https://prized.dev/docs/billing#free-credit
domain: prized.dev
brand: Prized
value: $30 云开发机额度
value_num: 30
cost: 真正免费
value_tier: mid
utility: true
backlogged: false
highlight: 新工作区直接送 $30 云开发机额度、不用绑卡；只能用 Nano/Micro/Extra Small/Small 四档、同时 1 台，空闲 2 小时自动暂停只收磁盘费——$30 约够 Small 全开 9 天或每天开 8 小时用半个月
regions: '[全球] prized.dev 网页注册或 prized login 浏览器登录；机房在创建 box 时选'
kyc_level: none
identity_requirement: email
residency_requirement: none
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
vowifi: n/a
start: ''
end: ''
conditions: 每人一次，同邮箱、同 Google/GitHub 账号、同机器、同网络（近 30 天登过别人拿过额度的账号）都会判重，删掉工作区也不重发；免费额度只能开四档小机、同时 1 台；Medium 及以上要付费计划（API 返回 409 tier_unavailable）；非开发用途的长时间满 CPU 会被暂停工作区。
steps:
- 打开 prized.dev 注册，或在本机跑 prized login 用浏览器登录（代码智能体创建的账号须过检查）
- 在引导页选机型（Nano/Micro/Extra Small/Small）与区域，直接开一台 box
- 用 prized ssh 连上去装环境、跑任务
- 不使用时 pause，避免磁盘费累积；额度见底前决定是否买 $10 起的套餐
risk: 一次性、不补；同机器或同网络多账号会被判滥用并收回余额；暂停后磁盘仍按 $0.0001/GB·小时 计费，存大镜像照样烧钱；Medium 以上机型要付费；免费档 2 小时空闲自动暂停，长任务要自己设窗口或用 prized ssh 唤醒。
source: Prized 官方 Billing 文档 2026-12-01 实读（New workspaces get $30 of free credit, once per person … no card；额度不补、2 小时空闲自动暂停、免费档限 Nano/Micro/XS/Small 且同时 1 台、满 CPU 30 分钟审查、Sandboxes 免费档 10 个 × 2 vCPU/4GB/60 分钟）
last_verified: '2026-12-01'
verified: true
draft: false
title_en: '[Global] Prized: $30 of free cloud dev-machine credit in every new workspace, no card'
value_en: $30 of credit
highlight_en: A new workspace gets $30 of cloud dev-machine credit with no card on file — Nano, Micro, Extra Small or Small only, one box at a time, auto-paused after 2 hours idle with only disk billed; $30 is about nine days of a Small running nonstop or half a month at 8 hours a day
regions_en: '[Global] Sign up on prized.dev or sign in with `prized login`; pick the region when creating a box'
conditions_en: 'Once per person: the same email, Google or GitHub account, the same computer, or a network that recently took it for another account all count as a duplicate, even after deleting the first workspace. Free credit is limited to the four small sizes and one box at a time; Medium and larger need a plan (API returns 409 tier_unavailable); non-development work holding a full CPU gets the workspace paused.'
risk_en: One-off and never refilled; several accounts on the same machine or network get the credit clawed back as abuse; a paused box still pays disk by the GB-hour, so big images cost money; Medium and above need a paid plan; the 2-hour auto-pause will cut long jobs unless you change the window.
body_en: 'Prized bills cloud dev boxes by the second against a monthly plan from $10 to $1,000: an awake box pays its monthly price over 730 hours (a Small at $100/month is $0.137 an hour) and a sleeping box only pays $0.0001 per GB-hour of disk. A new workspace gets $30 of free credit, no card needed, and the onboarding tour starts a box on it. Limits on the free credit: only Nano, Micro, Extra Small or Small; one box at a time; an automated review starts if one process holds a full CPU for more than 30 minutes (builds, tests and agents keep running); a box auto-pauses after 2 hours idle, though not in its first 24 hours. The credit never refills: when it hits zero the boxes pause and the dashboard offers a one-time top-up from $10. Credit rolls over up to two months. Sandboxes on the free credit allow 10 at once, each up to 2 vCPU, 4GB and 60 minutes.'
steps_en:
- Sign up at prized.dev or run `prized login` in a browser
- On the tour pick a size (Nano/Micro/Extra Small/Small) and a region and launch a box
- Connect with `prized ssh` and set up your work
- Pause the box when idle so disk charges stay small, and decide on a $10+ plan before the credit runs out
source_en: Prized billing docs, read 2026-12-01 (new workspaces get $30 of free credit once per person with no card; no refill; 2-hour idle auto-pause; Nano/Micro/XS/Small and one box at a time on credit; 30-minute full-CPU review; sandboxes 10 × 2 vCPU/4GB/60 min)
---
Prized 按秒计费的云开发机（box）：每月 $10～$1,000 的套餐额度可以直接花在任何机型上，开机按「月价 ÷ 730 小时」计价，Small $100/月即 $0.137/小时；睡眠只收磁盘 $0.0001/GB·小时（Small 睡满一个月约 $22）。新工作区送 $30 免费额度、不用绑卡，tour 里直接开一台 box 就能用。免费额度下的限制：只能开 Nano / Micro / Extra Small / Small、同时只能 1 台、单个进程占满 CPU 超 30 分钟会触发自动审查（跑构建、测试、agent 这类开发任务不受影响）、2 小时无人使用自动暂停（首 24 小时不自动暂停）。额度不补充：花完后 box 自动暂停，控制台先弹一次性充值；额度可滚存最多两个月。另有 Sandboxes 免费档：最多 10 个沙箱、每个 2 vCPU / 4GB / 60 分钟。
