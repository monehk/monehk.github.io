---
title: '[美区/加区]WayMatrix 免费距离矩阵 API：每月25,000 elements、免绑卡'
url: waymatrix-free-matrix-api
category: software
link: https://www.waymatrix.io/pricing
domain: waymatrix.io
brand: WayMatrix
value: 25,000 elements/月
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 免费档 $0 且不用绑卡：每月 25,000 elements、60 请求/分钟、单请求最多 10,000 elements，matrix／directions／isochrone 三种接口都能用；用到额度就停，不会自动扣费
regions: '[美/加区] 目前只有北美路网与驾车（driving-car）profile'
kyc_level: none
identity_requirement: email
platform_requirement:
- web
geo_restriction:
- US
- CA
start: ''
end: ''
conditions: 注册账号即用，免费档需保留对 OpenStreetMap（ODbL 许可）与 WayMatrix 的署名；只有北美图与 driving-car，欧洲图、卡车 profile 尚未上线；免费档不接受 avoid_borders／avoid_polygons／optimized:false 这类慢速模式请求；单请求超过 10,000 elements 会被拒。
steps:
- 到 waymatrix.io 注册账号，在控制台拿 API key（免费档不填卡）
- 按文档调 /matrix、/directions 或 /isochrone，注意单次 ≤10,000 elements
- 页面上保留 OpenStreetMap 与 WayMatrix 的署名
- 在控制台看当月 elements 用量，超了等下月或升 Starter（$29/月 50 万）
risk: 只有北美+驾车，做欧洲或骑行路线用不了；免费档要求署名，正式产品里要留位置；beta 期路网重建会短暂停机几分钟；从结果建库再公开发布可能触发 ODbL 的 share-alike 义务。
source: WayMatrix 官方定价页
last_verified: '2026-12-02'
verified: true
draft: false
title_en: '[US/CA] WayMatrix free distance-matrix API: 25,000 elements a month with no card'
value_en: 25,000/mo
highlight_en: 'The free tier is $0 with no card: 25,000 elements a month, 60 requests a minute and up to 10,000 elements per request across matrix, directions and isochrone endpoints, and it stops at the allowance instead of billing you'
regions_en: '[US/CA] Only the North America graph and the driving-car profile are live today'
conditions_en: 'Sign up and use the free tier as-is: attribution to OpenStreetMap (ODbL) and WayMatrix is required. Only North America and the driving-car profile are available, and the free plan rejects slow-mode requests such as avoid_borders, avoid_polygons or optimized:false.'
risk_en: Only North America and driving, so European or cycling routes are out; attribution is mandatory on the free tier; the beta rebuild takes the service down for a few minutes; publishing a database built from results may trigger the ODbL share-alike clause.
body_en: 'WayMatrix''s pricing page is explicit: the Free plan is $0 with no card required and includes 25,000 elements a month, 60 requests per minute and up to 10,000 elements per request, covering matrix, directions and isochrones. Requests past the allowance are refused rather than billed, and failed 4xx or 5xx calls cost nothing. One element is one origin paired with one destination, so 200 origins against 150 destinations spends 30,000 elements however many requests you split it into. Durations and distances you compute are yours to cache and store.'
steps_en:
- Create an account at waymatrix.io and copy the API key; no card is needed on the free tier
- Call /matrix, /directions or /isochrone, keeping each request at 10,000 elements or less
- Keep the OpenStreetMap and WayMatrix credits visible wherever you show results
- Watch monthly element usage in the dashboard and upgrade to Starter at $29 for 500,000 if you outgrow it
source_en: WayMatrix official pricing page
---
WayMatrix 定价页写得很直白：免费档 $0、no card required，含每月 25,000 elements、60 requests/minute、单次请求最多 10,000 elements，matrix、directions 与 isochrones 都能跑；超出额度直接拒绝而不是计费，失败（4xx/5xx）不扣 elements。一个 element = 一个起点配一个终点，200 起点 × 150 终点 = 30,000 elements，拆成多少次请求都一样。数据来自 OpenStreetMap，时长与距离结果可以自己缓存保存。
