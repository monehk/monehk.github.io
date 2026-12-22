---
title: '[全球]免费VPS永久$0：weeny.cloud 1核1GB/10GiB，免绑卡、闲置30分钟休眠'
url: weeny-cloud-free-vps
category: cloud
link: https://weeny.cloud/
domain: weeny.cloud
brand: weeny.cloud
value: $0/月 永久免费 VPS（1核/1GB/10GiB）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 免绑卡、邮箱验证码登录就能开：头 7 天给 4GB 内存，之后回到 1GB 永久免费（1 核/10GiB 盘）；闲置 30 分钟自动休眠，有人访问才唤醒
meta_desc: weeny.cloud免费VPS永久$0：1核1GB/10GiB、免绑卡、邮箱验证码登录，头7天4GB后降1GB，闲置30分钟休眠、访问唤醒。
regions: '[全球] 邮箱验证码登录，不要手机、不绑卡；机房在 Hetzner 欧盟区，不能选地区'
kyc_level: none
identity_requirement: email
residency_requirement: none
phone_requirement: none
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 免绑卡、只要邮箱（验证码登录）；头 7 天 4GB 内存，之后自动降到 1GB；免费名额 subject to availability，官方名额页与首页口径不一致；自定义域名与 24 小时常驻要付费，直接开 TCP/UDP 端口需要试用或付费档；禁挖矿与未认证的公开代理，个人自用的认证代理可以经站方 HTTPS 走；重要数据自己导出，别只靠它的备份。
steps:
- 打开 weeny.cloud，用邮箱收验证码登录（不要手机、不绑卡）
- 在控制台创建免费服务器；头 7 天是 4GB 内存，之后自动降到 1GB
- 用 root/SSH 登录，或走官方 CLI：npx weeny-cloud create 建机、push 部署应用
- 把要留住的数据放 $WEENY_DATA_DIR，部署与回滚都不动它
- 要 24 小时常驻或自定义域名时换付费档，直接开 TCP/UDP 端口需要试用或付费档
risk: '闲置 30 分钟就休眠，定时任务、常驻 bot 与长连接跑不了；24 小时常驻要付费（$3/月起）；每月出站 50GB 后压到 1Mbps；免费档无 SLA，赔偿上限为近三个月已付费用（即 0）。'
source_url: https://weeny.cloud/pricing
source: 官方定价页 weeny.cloud/pricing（2026-12-13 实读：free $0/mo、1 vCPU/1GB/10GiB、900Mbps 共享、50GB 出站、闲置休眠、头 7 天 4GB 后 1GB、超量只限速；teeny $3/月为常驻档）+ 官方 /free 页（休眠与唤醒、自定义域名与常驻属付费、备份不保证最新、容量有限需先问）+ 官方 /countdown 页（已抢完、「Not planned before 30 November」，落款未更新）+ 官方 ToS 2026-11-15.v1 与 AUP 2026-11-28（先暂停后问话、赔偿上限=近三个月已付费用、禁挖矿与未认证公开代理、认证个人代理可经 app HTTPS）+ 官方 privacy 2026-12-08（邮箱即全部账号、Hetzner 欧盟机房）+ Companies House：TEPID INNOVATIONS LIMITED（UK 15294288，2023-11-20 注册，一人公司，确认声明应于 2026-12-03 提交、已逾期）+ 品牌活跃度：Wayback 首抓 2026-11-06、Show HN 2026-11-06、npm weeny-cloud 自 2026-07-23 起共 35 版（最新 0.19.2，2026-12-11）、status 页自 2026-11-15 起监控（观测探针 99.94%/99.96%）
last_verified: '2026-12-13'
verified: true
draft: false
title_en: '[Global] weeny.cloud free VPS forever: 1 vCPU, 1GB, no card'
value_en: $0/mo VPS free forever (1 vCPU, 1GB, 10GiB)
highlight_en: 'No card, just an emailed code: seven days at 4GB of RAM, then 1GB free forever on a 1 vCPU/10GiB box that sleeps after 30 quiet minutes and wakes on a visit'
meta_desc_en: 'weeny.cloud gives a free forever VPS: 1 vCPU, 1GB RAM, 10GiB disk, no card and email sign-in, 4GB for the first seven days, sleeping after 30 idle minutes.'
regions_en: '[Global] Sign in with an emailed code, no phone and no card; servers sit in Hetzner EU datacenters with no region choice'
conditions_en: 'No card, only an email for the sign-in code; the first seven days run at 4GB of RAM and then drop to 1GB; free places are subject to availability and the official availability page disagrees with the home page; custom domains and always-on operation are paid, while direct TCP/UDP ports need a trial or a paid plan; mining and unauthenticated open proxies are banned, while an authenticated personal proxy can go over the provider''s HTTPS URL; export your own data rather than relying on its backups.'
risk_en: 'It sleeps after 30 idle minutes, so scheduled jobs, always-on bots and long connections do not run; always-on uptime is paid from $3 a month; outbound past 50GB a month is throttled to 1Mbps; the free tier has no SLA and liability is capped at fees paid in the last three months, which is nothing.'
body_en: 'Weeny.cloud is run by Tepid Innovations, a small UK outfit that sells itself as a Linux server for AI coding agents, and the brand is less than two months old with the free plan at $0 a month forever; The server has 1 vCPU, 1GB of RAM and a 10GiB persistent disk with root, SSH, HTTPS and backups, and signing up takes only an emailed code, no card and no phone number; The first seven days run at 4GB of RAM and the box then settles at 1GB, with a paid plan keeping the larger size; Outbound traffic is 50GB a month, charged nothing beyond that but throttled to 1Mbps, while bandwidth tops out around 900Mbps up and down, shared with other servers; Its temperament is sleep, since after 30 quiet minutes the server suspends itself and the next visit spends a moment waking it, which suits a small site, a demo or a tool you open now and then rather than scheduled jobs, bots that must stay online or connections held open around the clock; Custom domains and always-on operation are paid, with the always-on plan starting at $3 a month and a 99.9% SLA, while direct TCP/UDP ports need a trial or a paid plan, and the free plan has no SLA, backups are periodic rather than guaranteed, deleting the server deletes the data, and the operator suspends first when something is actively harming others and asks afterwards, with liability capped at the fees paid in the last three months, which on a free plan is zero.'
steps_en:
- Open weeny.cloud and sign in with an emailed code (no phone, no card)
- Create the free server in the dashboard; it runs at 4GB for seven days and then drops to 1GB
- 'Log in as root over SSH, or deploy with the official CLI: npx weeny-cloud create, then push your app'
- Keep the data you want to retain in $WEENY_DATA_DIR, which deploys and rollbacks leave alone
- Move to a paid plan when you need always-on operation or a custom domain, and a trial or paid plan for direct TCP/UDP ports
source_en: 'Official pricing page weeny.cloud/pricing (read 2026-12-13: free at $0/mo with 1 vCPU, 1GB RAM, 10GiB disk, 900Mbps shared, 50GB outbound, sleeps when idle, seven days at 4GB then 1GB, throttle rather than per-GB charges; the always-on teeny plan at $3/mo) + official /free page (sleep and wake on request, custom domains and always-on are paid, backups are periodic and may miss the latest writes, capacity is finite so ask first) + official /countdown page (every place claimed, "Not planned before 30 November", not updated since) + official ToS 2026-11-15.v1 and AUP 2026-11-28 (suspend first and ask later, liability capped at the fees of the last three months, no mining or unauthenticated open proxies, authenticated personal proxies allowed over the app HTTPS URL) + official privacy page 2026-12-08 (the email address is the whole account, Hetzner servers in the EU) + Companies House: TEPID INNOVATIONS LIMITED (UK 15294288, incorporated 2023-11-20, one-person company, confirmation statement due 2026-12-03 and overdue) + activity: first Wayback capture 2026-11-06, Show HN 2026-11-06, npm weeny-cloud since 2026-07-23 with 35 versions (latest 0.19.2 on 2026-12-11), status page monitoring since 2026-11-15 (probes at 99.94% and 99.96%)'
brand_en: weeny.cloud
---

weeny.cloud 是英国小厂 Tepid Innovations 做的「给 AI 编程助手用的 Linux 服务器」，品牌上线不到两个月，免费档 $0/月、永久有效；给一台 1 vCPU、1GB 内存、10GiB 持久盘的机器，自带 root、SSH、HTTPS 和备份，注册只要一个邮箱验证码，不绑卡也不要手机号；头七天是 4GB 内存的满配置，到期自动回到 1GB，想长期留在 4GB 得上付费档；出站每月 50GB，用完不额外收费、只把速度压到 1Mbps，上下行带宽上限 900Mbps 且多人共享；它的脾气是「睡」，闲置 30 分钟自动休眠、有人访问才唤醒，适合小网站、演示页和偶尔用的小工具，定时任务、常驻 bot 和长连接在睡着的时候跑不了；自定义域名与 24 小时常驻是付费功能（常驻档 $3/月起，带 99.9% SLA），直接开 TCP/UDP 端口需要试用或付费档，免费档没有 SLA，备份周期性地做、不保证包含最新写入，删掉服务器数据也跟着没了，条款写明遇到正在害人的情况先暂停后问话、赔偿上限只到近三个月已付费用（免费档即 0）。
