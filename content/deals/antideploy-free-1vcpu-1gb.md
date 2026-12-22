---
title: '[全球]Antideploy免费1核1G应用：送1个Postgres+无限静态站，免绑卡'
url: antideploy-free-1vcpu-1gb
category: cloud
link: https://antideploy.com/pricing
domain: antideploy.com
brand: Antideploy
value: 1 vCPU / 1 GB + 1 个 Postgres（$0/月）
value_num: 0
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 免绑卡、免电话验证：1 个常驻应用（1 vCPU / 1 GB）+ 1 个 Postgres + 无限静态站，每月 30 次部署、100 小时唤醒时长，睡醒即用
regions: '[全球] 应用跑在Antideploy云端（第三方实测新加坡节点），GitHub/Google/邮箱登录'
kyc_level: none
start: ''
end: ''
conditions: 免费档1个带服务器的应用、1个Postgres、1个存储桶、静态站不限、30次成功部署/月、每应用3个定时任务、每月100小时唤醒；不支持自定义域名（要升级Go档）；只有Postgres、无MySQL/Redis；别用脚本保活。
steps:
- 打开 antideploy.com，用 GitHub / Google / 邮箱登录（邮箱走一次性链接）
- 新建应用：传本地文件夹、连 GitHub 仓库，或让 AI 智能体按 agent.md 自动部署
- 部署完拿到 xxx.antideploy.app 地址与自动 HTTPS
- 在面板里建 1 个 Postgres、配环境变量，需要定时任务就加 cron（最短 5 分钟一次）
risk: 新平台（付费档按卢比起价），免费额度随时可能调整；每月 100 小时唤醒时长约等于每天 3 小时，跑保活脚本 4 天就烧光，之后只能等下月；休眠后首次访问要等几秒；免费档不能绑自己的域名，只有 Postgres；数据放在别人机器上，重要内容要自己留备份。
source_url: https://www.free8.net/thread-291576-1-1.html
source: free8.net「antideploy免费 1 核 1G不用绑卡速领」（2026-11-08，11 回复）+ Antideploy 官方定价页（2026-11-21 核验）+ 第三方实测（2026-11-08 / 11-14）
last_verified: '2026-11-21'
verified: true
draft: false
title_en: '[Global] Antideploy free 1 vCPU / 1 GB app: 1 Postgres and unlimited static sites, no card'
value_en: 1 vCPU / 1 GB plus 1 Postgres ($0/month)
highlight_en: 'No card and no phone verification: one always-on app at 1 vCPU / 1 GB, one Postgres database, unlimited static sites, 30 deploys a month and 100 awake hours, waking from idle on the next visit.'
regions_en: '[Global] Apps run on Antideploy''s cloud (Singapore nodes in third-party tests); sign in with GitHub, Google or email'
conditions_en: Free covers one server-backed app, one Postgres, one bucket, unlimited static sites, 30 successful deploys a month, three cron jobs per app and 100 wake-hours a month; no custom domains without the paid Go tier; Postgres only, no MySQL or Redis; do not keep apps alive with scripts.
risk_en: A new platform (paid plans are priced in rupees) whose free limits can change. The 100 awake hours a month work out to about 3 hours a day, so a keep-alive script burns them in 4 days and the app then waits for next month. Cold starts take a few seconds, custom domains are not available on the free plan, only Postgres is offered, and your data sits on someone else's machine, so keep your own backup.
body_en: 'A deployment platform launched in 2026 whose free tier is not a demo: unlimited static sites free forever, one server-backed app (one shared vCPU and 1GB, sleeping when idle and waking on the next visit), one Postgres database and one storage bucket, 30 successful deploys a month with failures free, three cron jobs per app and pre-deploy checks, environment variables, logs and deploy history all included. Deploy from a GitHub repo, a local folder or an AI agent''s push, with a username.antideploy.app subdomain and automatic HTTPS. Forum tests found no card or phone verification, sign-in by GitHub, Google or email (a one-time link valid 15 minutes), two files live in about 2.5 to 3 minutes, 1GB of RAM measuring about 965MB and a cold wake from idle in roughly five seconds. The hard cap is 100 wake-hours a month, with emails at 80 and 100, after which the app pauses until the 1st with code, files, database and address kept.'
steps_en:
- Open antideploy.com and sign in with GitHub, Google or email (the email route sends a one-time link)
- Create an app from a local folder, a GitHub repository, or by letting a coding agent follow agent.md
- Use the xxx.antideploy.app address and automatic HTTPS once the deploy finishes
- Create the one Postgres database, set environment variables, and add cron jobs if needed (5 minute minimum)
source_en: free8.net thread on the free 1 core / 1 GB Antideploy offer with no card (2026-11-08, 11 replies) plus the Antideploy official pricing page (checked 2026-11-21) and hands-on tests (2026-11-08 and 2026-11-14)
---
2026年新上线的部署平台，免费档不是demo：静态站点不限量、永久免费；带服务器的应用1个（1共享vCPU+1GB内存，没人访问就休眠、下次访问自动唤醒）；1个Postgres数据库和1个存储桶；每月30次成功部署（失败不计）；每应用3个定时任务，预部署检查、环境变量、日志、部署历史都在免费档。GitHub仓库、本地文件夹或让AI智能体直接推都能部署，送username.antideploy.app子域名与自动HTTPS。论坛实测：不用绑卡、不用电话验证，GitHub/Google/邮箱（一次性登录链接15分钟有效）都能进；传两个文件到上线约2分半到3分钟，1GB内存实测约965MB，闲置冷启动约5秒。硬上限是每月100小时唤醒时长：80与100小时各发邮件提醒，超了应用暂停到下月1号，代码、文件、数据库与地址都保留。
