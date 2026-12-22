---
title: '[全球]Worklittle Jobs API：搜职位/公司/薪资接口免费用，每月1,000条职位返回'
url: worklittle-jobs-api-free-quota
category: software
link: https://docs.worklittle.com/jobs/get-started/pricing
domain: worklittle.com
brand: Worklittle
value: 每月1,000条职位+10,000次详情
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: API key 免费；职位搜索每月 1,000 条、职位详情 10,000 次、公司 1,000 条、薪资均值与地图各 1,000 次、统计 100 次，超额只返回 429 不扣钱；只有「代投递」按 $0.20/次收费
regions: '[全球] 线上注册即可，免费创建个人 API key'
kyc_level: none
identity_requirement: email
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 注册账号拿 API key（个人工作区），配额按 key 算；只有读接口免费，投递与文档按次收费；超额后要等每月 1 日 UTC 重置，不会自动转付费；同一搜索重复调用有缓存，缓存命中仍算一次配额。
steps:
- 到 docs.worklittle.com 注册并在控制台创建个人 API key
- 调 GET https://api.worklittle.com/jobs?q=…&location=… 搜职位，注意 limit 越大消耗配额越多
- 需要详情时调 /jobs/{id}，需要市场面调用 /jobs/stats（每月 100 次，省着用）
- 看响应里的 meta.quota 与 /usage 控制用量，别碰 POST /v1/apply（收费）
risk: 免费额度只有读接口，代投递 $0.20/次且一旦进入 awaiting_input 就计费；配额按条数算，一次 limit=50 的搜索等于 50 条；统计接口每月仅 100 次，容易一下用完；职位库以欧美岗位为主，中文岗位少。
source: Worklittle 官方文档 Jobs API 定价页与 Rate limits 页
last_verified: '2026-12-02'
verified: true
draft: false
title_en: '[Global] Worklittle Jobs API: free job, company and salary endpoints with 1,000 job results a month'
value_en: 1,000 jobs/mo
highlight_en: 'API keys are free and the read endpoints are free within monthly quotas: 1,000 job results, 10,000 job-detail requests, 1,000 companies, 1,000 salary and map calls and 100 stats calls, with 429s instead of charges when you go over'
regions_en: '[Global] Sign up online and create a free personal API key'
conditions_en: Create an account and a personal API key; only read endpoints are free, while applications and documents are billed per call; over-quota calls wait for the monthly reset; repeated identical searches are cached but still count against the quota.
risk_en: Only reading is free; auto-applying costs $0.20 per application and is charged once a status reaches awaiting_input; a limit=50 search spends 50 of the quota; the stats endpoint runs out after 100 calls; the catalogue leans to US and European roles.
body_en: Worklittle's official pricing page lists free API keys and free read access within monthly quotas. On a personal workspace GET /jobs returns 1,000 jobs a month, /jobs/{id} allows 10,000 requests, /companies 1,000 results, /jobs/salary-average and /jobs/map 1,000 each and /jobs/stats 100; going over returns 429 QUOTA_EXCEEDED and never charges, with quotas resetting at 00:00 UTC on the 1st. What is paid is auto-applying at $0.20 per application ($0.05 on a personal key with Worklittle Pro) and resume or cover-letter generation at $0.01 each. Request limits are 60 a minute and responses carry meta.quota so you can track usage.
steps_en:
- Sign up through docs.worklittle.com and create personal API credentials
- Search with GET https://api.worklittle.com/jobs?q=...&location=... and keep limit small because every returned job counts
- Fetch /jobs/{id} for details and /jobs/stats sparingly, since stats allows only 100 calls a month
- Track meta.quota and /usage, and avoid POST /v1/apply, which is charged per application
source_en: Worklittle official Jobs API pricing and rate-limit docs
---
Worklittle 官方文档的定价页写明：API key 免费，搜索、职位详情、公司、薪资均值、地图、市场统计这些读接口都免费，只按每月配额限流——个人工作区 GET /jobs 每月 1,000 条职位返回、/jobs/{id} 10,000 次请求、/companies 1,000 条、/jobs/salary-average 与 /jobs/map 各 1,000 次、/jobs/stats 100 次，超过配额返回 429 QUOTA_EXCEEDED，从不扣费，每月 1 日 00:00 UTC 重置。真正收费的是代投递 POST /v1/apply（每份 $0.20，Worklittle Pro 个人 key $0.05）与简历/求职信生成（各 $0.01，草稿也算）。请求频率 60 次/分钟，响应里带 meta.quota 方便自查。
