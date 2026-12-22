---
title: '[全球]Fly.io免费计划：最多3台Machine，绑卡后每月$5用量'
url: flyio-free-plan
category: cloud
link: https://fly.io/docs/about/free-plan/
domain: fly.io
brand: Fly.io
value: 每月 $5 用量 / 最多 3 台 Machine（$0/月，需绑卡）
value_num: 5
cost: 免费试用
funding_requirement: card_verify
value_tier: low
utility: true
backlogged: false
highlight: 官方文档写明新账号默认进 Free 计划、不过期：不绑卡只有一次性 $1 额度（7 天过期），绑卡后每月 $5 用量，可抵 Machine、卷、流量与 $4 的 Managed Postgres Developer 档；最多 3 台 Machine，最小常驻机 256MB 约 $2.19/30 天
regions: '[全球] 仅限个人组织（personal organization）'
kyc_level: none
identity_requirement: email
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 仅个人组织可用、1名成员；不绑卡只有$1/7天，用完或过期后不能新建资源；每月$5需绑卡，每张卡只能挂一个Free组织；最多3台Machine，不含performance机型；不提供独立IPv4、静态出口IP与Tigris/Upstash等扩展。
steps:
- 在 fly.io 注册，账号默认进入 Free 计划（个人组织）
- 绑定信用卡，拿到每月 1 号发放的 $5 用量（不绑卡只有 7 天 $1）
- 用 flyctl 部署，加 fly deploy --ha=false 让每个应用只开 1 台 Machine
- 在 Billing 页盯用量，接近 $5 前缩机或停机，避免整月转按量计费
risk: 当月用量超过$5会自动转Pay As You Go，整月用量从第一分钱按标准价计费（不只收超出部分）；免卡的$1额度7天就过期；定价页另写「除关联组织外所有组织都需绑信用卡」，与Free计划免卡说法不一致（待核实）；免费计划不再享受旧的$5以下账单豁免。
source_url: https://fly.io/docs/about/free-plan/
source: Fly.io 官方文档 Free Plan 与 Resource Pricing（2026-12-05 实读：Every new Fly.io account starts on the Free plan — $1 of credit with no credit card（one-time, expires after 7 days）、$5 of usage every month once you add a card、It doesn't expire；Machines up to 3、Volumes up to 5GB each；超 $5 自动转 Pay As You Go 且整月按标准价计费；shared-cpu-1x 256MB $2.19/month）；2026-12-13 复核 fly.io/docs/about/free-plan：不绑卡一次性 $1、7 天有效，绑卡后每月 $5 用量额度、加卡不转按量计费，条款未变
last_verified: '2026-12-05'
verified: true
draft: false
title_en: '[Global] Fly.io Free plan: up to 3 Machines, $5 a month with a card'
value_en: $5 of usage a month / up to 3 Machines ($0 a month, card required)
highlight_en: 'Fly.io''s docs say every new account starts on the Free plan, which does not expire: a one-time $1 credit without a card (expires after 7 days), or $5 of usage every month once a card is added, covering Machines, volumes, data transfer and the $4 Managed Postgres Developer plan; up to 3 Machines, with the smallest always-on 256MB Machine at about $2.19 per 30 days'
regions_en: '[Global] Personal organization only'
conditions_en: Personal organization only, 1 member; without a card only $1 for 7 days, after which no new resources can be created; the monthly $5 needs a card, and each card can be on only one Free organization; up to 3 Machines, no performance Machines; no dedicated IPv4, static egress IPs or extensions such as Tigris and Upstash.
risk_en: Going over $5 in a month moves the organization to Pay As You Go automatically, and the whole month is billed at standard rates from the first cent, not just the overage; the no-card $1 credit expires after 7 days; the pricing page also says all organizations except linked ones need a credit card on file, which conflicts with the no-card Free plan (to be confirmed); Free plan organizations do not get the old under-$5 waiver.
body_en: 'Fly.io is a PaaS (apps run as images on Fly Machines; it is not a VPS). New accounts start on the Free plan, for the personal organization only and with no expiry: a one-time $1 credit without a card that expires after 7 days, or $5 of usage on the 1st of every month once a card is added, covering Machines, volumes and snapshots, data transfer, Sprites and one $4 Managed Postgres Developer cluster. Limits are 1 member, up to 3 Machines (no performance Machines), volumes up to 5GB each and up to 3 Sprites. The smallest always-on Machine, shared-cpu-1x with 256MB in iad or ewr, costs about $2.19 per 30 days; fly deploy starts 2 Machines per app by default, and --ha=false lets you run 3 apps.'
steps_en:
- Sign up at fly.io; the account starts on the Free plan (personal organization)
- Add a credit card to get $5 of usage on the 1st of each month (without a card, only $1 for 7 days)
- Deploy with flyctl, using fly deploy --ha=false to run 1 Machine per app
- Watch usage on the Billing page and scale down or stop Machines before $5 to avoid a full month of pay-as-you-go billing
source_en: 'Fly.io official docs, Free Plan and Resource Pricing (read 5 December 2026: every new account starts on the Free plan, $1 of credit with no credit card (one-time, expires after 7 days), $5 of usage every month once you add a card, it does not expire; up to 3 Machines, volumes up to 5GB each; going over $5 moves you to Pay As You Go with the whole month billed at standard rates; shared-cpu-1x 256MB $2.19/month)'
---
Fly.io是PaaS（应用打包成镜像跑在Fly Machines上，不是VPS）。新账号默认进Free计划，个人组织专用、不过期：不绑卡送一次性$1额度、7天过期；绑卡后每月1号发$5用量，可抵Machine、卷与快照、流量、Sprites和1个$4的Managed Postgres Developer集群。限1名成员、最多3台Machine（不含performance机型）、单卷≤5GB、Sprites最多3个。最小常驻机shared-cpu-1x 256MB在iad/ewr约$2.19/30天；fly deploy默认每应用开2台，加--ha=false可跑3个应用。
