---
title: '[全球]Cloudflare Workers免费层'
url: cloudflare-workers-free
category: cloud
link: https://developers.cloudflare.com/workers/platform/limits/
domain: cloudflare.com
brand: Cloudflare
value: 免费
value_num: 0
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 每天 10 万请求 + 100 个 Worker + 静态资源无限，免信用卡
regions: '[全球] 边缘网络节点（无需备案）'
kyc_level: none
start: '2021-11-01'
end: ''
conditions: 免费账号即可；每日额度00:00 UTC重置；超限返回1027错误（可设为bypass）。
steps:
- 注册 Cloudflare 账号并开通 Workers
- 安装 wrangler 或直接在 Dashboard 建 Worker
- 绑定自定义域名（可选）后部署
risk: 10ms CPU 限制对重计算不友好；免费层无 SLA，商用关键业务需评估升级。
source: Cloudflare 官方 Workers 限额与定价文档（2026-11 核对）
last_verified: '2026-11-19'
verified: true
draft: false
title_en: '[Global] Cloudflare Workers free tier'
value_en: Free
highlight_en: 100,000 requests a day, 100 Workers and unlimited static assets, no credit card
regions_en: '[Global] Edge nodes worldwide, with no ICP filing needed'
conditions_en: A free account; quotas reset at 00:00 UTC; overage returns error 1027, which can be set to bypass.
risk_en: The 10ms CPU limit is unfriendly to heavy computation; the free tier has no SLA, so assess an upgrade for business-critical use.
body_en: Workers Free allows 100,000 requests a day at 10ms of CPU and 128MB of memory each with 50 subrequests, up to 100 Workers and unlimited free static asset requests; KV gives 100,000 reads and 1,000 writes a day.
steps_en:
- Register a Cloudflare account and enable Workers
- Install wrangler or create a Worker straight in the dashboard
- Bind a custom domain (optional) and deploy
source_en: Cloudflare official Workers limits and pricing docs (checked 2026-11)
---
Workers Free：每天100,000次请求、每次10ms CPU、128MB内存、单次50个子请求，最多100个Worker，静态资源请求免费且不限量；KV每天10万次读、1,000次写。
