---
title: '[全球]Render免费档：512MB Web Service，每月750实例小时'
url: render-free-tier
category: cloud
link: https://render.com/docs/free
domain: render.com
brand: Render
value: 512MB Web Service（$0/月）+ 750 实例小时/月
value_num: 0
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 免费 Web Service 512MB / 0.1 CPU、$0/月；每个 workspace 每自然月 750 免费实例小时，正好一台常开；休眠（15 分钟无入站流量）期间不消耗小时，用完当月全部免费 Web 服务暂停到下月 1 号
regions: '[全球] 免费 Web Service 可选区域以控制台为准；免费静态站不限区域'
kyc_level: none
identity_requirement: email
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 免费档免绑卡；750 小时按 workspace 计、不结转；免费 Web Service 15 分钟无入站流量自动休眠，下次请求唤醒约 1 分钟；免费 Postgres 每个 workspace 只能有 1 个、创建 30 天后过期删库；免费 Key Value 只有 25MB；免费档共用每月出站带宽额度，超了另算。
steps:
- 在 render.com 用 GitHub/GitLab 或邮箱注册
- New → Web Service（或 Static Site），选 Free 计划（$0/month）
- 连仓库或用 Docker 镜像部署，免费档 512MB / 0.1 CPU
- 在 Billing 里看 Free instance hours 用量：休眠不计时，别让常开服务把 750 小时吃光
- 需要数据库就另开 Free Postgres，记住 30 天到期，别把重要数据放进去
risk: 750 小时是「每 workspace 每自然月」且不结转，一台常开正好用完，再开第二台就会把当月免费额度提前吃光、全部免费 Web 服务一起停到下月；免费 Postgres 30 天到期会被删，不能当生产库；免费服务 15 分钟无流量就休眠，冷启动约 1 分钟，不适合当接口网关或定时任务宿主。
source_url: https://render.com/docs/free
source: Render 官方文档 Free（2026-12-22 实读：Render grants 750 Free instance hours to each workspace per calendar month、spun-down services don't consume Free instance hours、用完 suspend 到下月、每月重置不结转、spins down a Free web service that goes 15 minutes without inbound traffic、Free Render Postgres databases expire 30 days after creation、Only one Free Render Postgres database per workspace、静态站免费）＋定价页免费档 512MB / $0/month
last_verified: '2026-12-22'
verified: true
draft: false
title_en: '[Global] Render free tier: a 512MB web service and 750 instance hours a month'
value_en: 512MB web service ($0/month) plus 750 instance hours a month
highlight_en: A free web service with 512MB RAM and 0.1 CPU at $0/month; each workspace gets 750 free instance hours per calendar month, enough for one always-on service, and a spun-down service does not consume them
regions_en: '[Global] Free web service regions depend on the dashboard; free static sites are not region-bound'
conditions_en: No card needed for the free tier; the 750 hours are per workspace, per calendar month and do not roll over; a free web service spins down after 15 minutes without inbound traffic and wakes in about a minute; only one free Postgres per workspace and it expires 30 days after creation; free Key Value is 25MB; free services share the monthly outbound bandwidth allowance.
risk_en: 'The 750 hours are per workspace per calendar month and do not roll over, so one always-on service uses them all and a second one can exhaust the month early and suspend every free web service until the 1st; a free Postgres is deleted after 30 days, so it cannot hold real data; free services sleep after 15 minutes idle with about a minute of cold start, which rules out gateways and cron hosts.'
body_en: 'Render is a PaaS: you deploy a web service, a static site, a Postgres database or a Key Value store from a repo or a Docker image. The free tier costs $0 and needs no card. A free web service gets 512MB of RAM and 0.1 CPU, and each workspace gets 750 free instance hours per calendar month, which is exactly one service running non-stop; spun-down services do not consume the hours, and once they run out every free web service is suspended until the start of the next month. A free service spins down after 15 minutes without inbound traffic and wakes on the next request. Static sites are free without limits on hours. Free Postgres is capped at one per workspace and expires 30 days after creation; free Key Value is 25MB.'
steps_en:
- Sign up at render.com with GitHub, GitLab or email
- New → Web Service (or Static Site) and pick the Free plan at $0/month
- Connect a repo or deploy a Docker image; the free plan gives 512MB and 0.1 CPU
- 'Watch Free instance hours in Billing: spun-down time is free, so do not let an always-on service burn the 750'
- If you need a database, create a Free Postgres and remember it is deleted after 30 days
source_en: 'Render official Free docs (read 22 December 2026: 750 Free instance hours per workspace per calendar month, spun-down services do not consume them, services are suspended until the next month when they run out, no rollover, a free web service spins down after 15 minutes without inbound traffic, free Postgres expires 30 days after creation, one free Postgres per workspace, static sites free) plus the pricing page free plan at 512MB and $0/month'
---
Render 是 PaaS：从仓库或 Docker 镜像部署 Web Service、静态站、Postgres、Key Value。免费档 $0、不用绑卡：免费 Web Service 给 512MB 内存 / 0.1 CPU，每个 workspace 每自然月 750 免费实例小时，正好够一台常开；休眠期间不计时，小时用完当月所有免费 Web 服务一起暂停到下月 1 号。免费服务 15 分钟没有入站流量就休眠，下次请求约 1 分钟唤醒。静态站免费、不占实例小时；免费 Postgres 每个 workspace 只能 1 个、创建 30 天后过期删库；免费 Key Value 25MB。适合放个小站、webhook 或 demo，不适合当生产库或定时任务宿主。
