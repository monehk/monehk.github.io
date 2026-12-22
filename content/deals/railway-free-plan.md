---
title: '[全球]Railway免费计划：每月$5用量，免绑卡、不过期（1核/0.5GB）'
url: railway-free-plan
category: cloud
link: https://railway.com/pricing
domain: railway.com
brand: Railway
value: 每月 $5 用量 / 1 vCPU / 0.5 GB 内存（$0/月，不过期）
value_num: 5
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 官方定价页写明 Free 计划 $0/月、每月 $5 用量额度、免绑卡、不过期：1 个项目最多 3 个服务，每服务最高 1 vCPU / 0.5 GB 内存，0.5 GB 卷存储；闲置休眠、请求唤醒
regions: '[全球] Railway新注册账号'
kyc_level: none
identity_requirement: email
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 免绑卡；1个项目/3个服务、每服务≤1 vCPU/0.5GB内存、0.5GB卷存储；闲置会休眠，Hobby起才常驻；自定义域名、定时任务、多区域仅试用期可用，Free只有2个服务域名；构建超时10分钟。
steps:
- 打开 railway.com 注册（免绑卡），新号先进入 30 天试用
- 从 GitHub 仓库、Docker 镜像或 Railway CLI 部署服务
- 试用结束后在 Plans 页降到 Free，按 1 个项目 / 3 个服务的限额重新部署
- 服务闲置会休眠、靠下次请求唤醒；需要常驻再升级 Hobby
risk: '不是常驻服务：5–10 分钟无出站流量就休眠，首个请求要等唤醒；试用结束或额度用完会停掉运行中的部署，要手动降到 Free 再部署；日志只留 3 天；Free 无托管数据库。'
source_url: https://railway.com/pricing
source: Railway 官方定价页（2026-12-05 实读：Free $0 per month — $5 of usage credits every month、No credit card required、1 project with up to 3 services、up to 1 vCPU and 0.5 GB of RAM per service、0.5 GB of volume storage、1 GB ephemeral disk、sleep after 5 to 10 minutes without outbound traffic、The Free plan does not expire；新账号 30-day trial 含一次性 $5 credits）
last_verified: '2026-12-05'
verified: true
draft: false
title_en: '[Global] Railway Free plan: $5 of usage a month, no card, no expiry'
value_en: $5 of usage a month / 1 vCPU / 0.5 GB RAM ($0 a month, no expiry)
highlight_en: 'Railway''s pricing page lists the Free plan at $0 a month with $5 of usage credits every month, no credit card and no expiry: 1 project with up to 3 services, up to 1 vCPU and 0.5 GB RAM per service and 0.5 GB of volume storage; services sleep when idle and wake on request'
regions_en: '[Global] New Railway accounts'
conditions_en: No card; 1 project with 3 services, up to 1 vCPU and 0.5 GB RAM per service, 0.5 GB of volume storage; services sleep when idle, with always-on compute from Hobby up; custom domains, cron jobs and global regions are trial only, and Free gets 2 service domains; builds time out after 10 minutes.
risk_en: 'It is not always-on: 5–10 minutes without outbound traffic puts it to sleep and the first request waits for a wake; the trial ending or credit running out stops running deployments, which must be moved to Free and redeployed; logs last 3 days; Free has no managed database.'
body_en: 'Railway is a PaaS (you deploy a code repo or Docker image; it is not a VPS and gives no root). The Free plan costs $0 a month with $5 of usage credits every month, no credit card and no expiry; 1 project with up to 3 services, up to 1 vCPU and 0.5 GB RAM per service, 0.5 GB of volume storage and 1 GB of ephemeral disk, with one-click Postgres, Redis, MySQL and MongoDB. Services sleep after 5 to 10 minutes without outbound traffic and wake on the next request. New accounts start with a 30-day trial: a one-time $5 credit and higher limits; when the trial ends or the credit runs out, deployments stop and you downgrade to Free on the Plans page and redeploy.'
steps_en:
- Sign up at railway.com (no card); new accounts start on a 30-day trial
- Deploy a service from a GitHub repo, a Docker image or the Railway CLI
- When the trial ends, downgrade to Free on the Plans page and redeploy within 1 project and 3 services
- Idle services sleep and wake on the next request; upgrade to Hobby if you need always-on
source_en: 'Railway official pricing page (read 5 December 2026: Free, $0 per month, $5 of usage credits every month, no credit card required, 1 project with up to 3 services, up to 1 vCPU and 0.5 GB RAM per service, 0.5 GB of volume storage, 1 GB ephemeral disk, sleep after 5 to 10 minutes without outbound traffic, the Free plan does not expire; new accounts get a 30-day trial with a one-time $5 credit)'
---
Railway是PaaS（部署代码仓库或Docker镜像，不是VPS、无root）。Free计划$0/月，每月含$5用量额度，免绑卡、不过期；1个项目最多3个服务，每服务≤1 vCPU/0.5GB内存，0.5GB卷存储、1GB临时盘，可一键部署Postgres/Redis/MySQL/MongoDB。服务5–10分钟无出站流量即休眠，下次请求唤醒。新号先走30天试用：一次性$5额度、限额更高，试用结束或额度用完会停掉部署，需在Plans页降到Free后重新部署。
