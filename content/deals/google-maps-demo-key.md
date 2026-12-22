---
title: '[全球]Google Maps Demo Key免绑卡：每个支持的API每天100次免费调用'
url: google-maps-demo-key
category: ai
link: https://developers.google.com/maps/demo-key
domain: developers.google.com
brand: Google Maps Platform
value: 每 API 每天 100 次（免绑卡）
value_num: 0
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 个人 Gmail 登录就能领 Demo Key，不开结算、不填卡；Maps JS（2D/3D、标记、Places UI Kit）、Places (New)、Geocoding v4、Compute Routes、Weather 等每天各 100 次，超量自动暂停到次日、不会扣费；只许原型测试，不能上生产
regions: '[全球] 个人 @gmail.com 账号（Workspace 不行）；禁售地区不可用，按当前 IP + 账号地区判定'
kyc_level: none
identity_requirement: email
residency_requirement: none
funding_requirement: none
platform_requirement:
- web
conditions: 个人 Google 账号并接受 Maps Demo 项目条款；每个账号同一时间只能有一个 Demo 项目；只覆盖官方支持清单里的 API 与功能，UGC 照片和评论不在内；每天每个 API 100 次，额度官方可随时调整；只许测试与原型，生产使用被条款禁止，也没有 SLA。
steps:
- 用个人 Gmail 登录，打开 developers.google.com/maps/demo-key，点 Get a Demo Key
- 接受 Maps Demo 项目条款，key 当场显示，同时会收到一封说明邮件
- 把 key 当普通 API key 用：写进环境变量或项目 secret，只调用支持清单里的 API
- 在 AI Studio Build 里做地图应用时点 Enable Google Maps，会自动发 key 并注入 GOOGLE_MAPS_PLATFORM_KEY
- 要上生产时给项目加结算账号或另建带结算的 key，代码里的 key 继续可用
risk: '额度只有每个 API 每天 100 次，一次调试就可能用光，超量要等次日；官方明写额度可随时调整或清零、Demo 项目可随时停用且无 SLA；只许测试，跑生产违反条款。'
source_url: https://developers.google.com/maps/demo-key
source: Google Maps Demo Key 官方页（2026-12-08 更新、2026-12-11 实读：免结算、个人 Gmail、每个支持的 API 每天 100 次、超量暂停不扣费、支持与排除清单）+ Maps Demo 项目条款（一账号一 Demo 项目、可随时调额度或停用、禁生产、无 SLA）+ Google AI Studio 文档（自动注入 GOOGLE_MAPS_PLATFORM_KEY、每天 100 次）
last_verified: '2026-12-11'
verified: true
draft: false
meta_desc: 'Google Maps Demo Key 免绑卡：个人 Gmail 即领，Maps JS、Places、路线与天气等每个 API 每天免费 100 次，超量暂停不扣费。'
title_en: 'Google Maps Demo Key: no card, 100 calls/day'
value_en: 100 calls a day per API, no card
highlight_en: 'A personal Gmail gets a Demo Key with no billing account and no card: Maps JS (2D/3D, markers, Places UI Kit), Places (New), Geocoding v4, Compute Routes, Weather and more at 100 requests a day each, paused until the next day instead of billed; prototyping only, never production'
regions_en: '[Global] A personal @gmail.com account (Workspace accounts are not eligible); prohibited territories are blocked, judged by your IP address plus account location'
conditions_en: A personal Google account and acceptance of the Maps Demo Project terms; one Demo Project per account at a time; only the APIs on the supported list, with no user-generated photos or reviews; 100 requests a day per API, a limit Google may change at any time; testing and prototyping only, with production use prohibited and no SLA.
risk_en: 'Each API gets only 100 calls a day, which one debugging session can burn, and overage waits for the next day; the terms say the allowance can be changed or zeroed and the demo project stopped at any time with no SLA; testing only, as production use breaks the terms; one demo project per account.'
body_en: 'The Maps Demo Key is Google''s way to try Google Maps Platform without a billing account: a personal @gmail.com account, no card, and 100 requests a day to each supported API. It covers the Maps JavaScript API (2D and 3D maps with satellite and terrain views, markers and info windows, custom styles, the Places UI Kit, drawing tools and the Place class), Places API (New), Geocoding API v4, Compute Routes, the Weather API and the Maps Experience agent tools, but not user-generated photos or reviews, and not Route Optimization, Solar or Nav Connect. When the daily limit is reached usage pauses until the next day with no risk of charges, though Google may change or zero the limits at any time. Inside AI Studio, a geospatial prompt brings up an Enable Google Maps card that provisions a demo key and injects it into the project''s secrets as GOOGLE_MAPS_PLATFORM_KEY. Production use is prohibited; to go live, add a billing account to the project or create a standard key with billing.'
steps_en:
- Sign in with a personal Gmail, open developers.google.com/maps/demo-key and select Get a Demo Key
- Accept the Maps Demo Project terms; the key is displayed at once and an email explains how to retrieve it
- Use the key like any API key, in an environment variable or project secret, and only against the supported APIs
- Building a map app in AI Studio — click Enable Google Maps and the key is provisioned and injected as GOOGLE_MAPS_PLATFORM_KEY
- For production, attach a billing account or create a billed key; the existing demo key keeps working
source_en: 'Google''s Maps Demo Key page (updated 8 December 2026, read 11 December 2026: no billing, personal Gmail, 100 requests a day per supported API, paused rather than charged, supported and excluded lists) plus the Maps Demo Project terms (one Demo Project per account, limits adjustable or zeroed, suspension without notice, no production use, no SLA) and the Google AI Studio docs (automatic GOOGLE_MAPS_PLATFORM_KEY injection, 100 calls a day)'
meta_desc_en: 'Google Maps Demo Key: a personal Gmail gets 100 free calls a day per supported API with no card or billing, paused not charged, for prototyping only.'
---
Google 的 Maps Demo Key 是给 Google Maps Platform 做原型用的免结算钥匙：个人 @gmail.com 账号登录就能领，不用绑卡、不用开结算账号，每个支持的 API 每天 100 次。覆盖 Maps JavaScript API（2D/3D 地图、卫星与地形、标记与信息窗、自定义样式、Places UI Kit、绘制工具、Place 类）、Places API (New)、Geocoding API v4、Compute Routes、Weather API 和 Maps Experience agent tools；不含用户照片与评论，也不含 Route Optimization、Solar、Nav Connect。当天额度用完就暂停到次日，不会产生扣费，但官方保留随时调整甚至清零额度的权利。在 AI Studio 里做地图应用时点一下 Enable Google Maps，它会自动建 Demo Key 并注入到项目的 GOOGLE_MAPS_PLATFORM_KEY。它只许测试和原型，上生产要加结算账号或另建带结算的 key。
