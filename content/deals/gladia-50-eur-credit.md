---
title: '[全球]Gladia新账号送€50语音转写额度：1年有效，约312小时（Solaria-3）'
url: gladia-50-eur-credit
category: ai
link: https://www.gladia.io/pricing
domain: gladia.io
brand: Gladia
value: €50（约312小时转写）
value_num: 50
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: 新账号一次性送50€、一年内有效但不续期：按现价约等于312小时Solaria-3异步转写、185小时Solaria-1或73小时实时转写；注册只填姓名邮箱密码、不要卡，支持100+语种与说话人分离
regions: '[全球] 线上注册（邮箱或Google），官方未写地区限制'
kyc_level: none
identity_requirement: email
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 每个新账号一次性发放；额度自发放起一年内有效、用完不续；无需绑卡，只有充值才要付款方式；超出免费额度按用量计费；企业版与自托管不在本活动内。
steps:
- 到 app.gladia.io 用邮箱或 Google 注册，填姓名与密码即可，不需要绑卡
- 登录后在 API keys 页复制默认 key，或新建一个专用 key
- 调 POST /v2/pre-recorded 做异步转写，或用 WebSocket 做实时转写，请求头带 x-gladia-key
- 在个人资料里关掉「模型训练」（自助版默认开启），再上传敏感录音
- 一年内把 50€ 用完，余额见 billing 页；用完不充值 API 会暂停
risk: '€50 是一次性额度，一年后作废；自助版默认把音频用于模型训练，敏感录音要先关掉；Solaria-3 只覆盖 5 种语言，更多语种要用单价更高的 Solaria-1；不充值 API 会暂停。'
source: Gladia 官方定价页 FAQ（2026-12-02 实读：New accounts get 50€ in free credits, valid for one year，约 312 小时 Solaria-3 异步／185 小时 Solaria-1／73 小时实时；Solaria-3 0.16€/hr、Solaria-1 0.27€/hr、实时 0.68€/hr；自助版默认 opt-in 模型训练、可在 profile 关闭）+ 官方文档 Getting started（一次性 grant，用完不续）+ 官方注册页（姓名、工作邮箱、密码与条款，无卡号字段）
last_verified: '2026-12-02'
verified: true
draft: false
title_en: '[Global]Gladia: new accounts get €50 of speech-to-text credit, valid one year (about 312 hours on Solaria-3)'
value_en: €50 (about 312 hours)
highlight_en: 'A one-time €50 credit valid for a year and not renewed: at current rates that is roughly 312 hours of async transcription on Solaria-3, 185 hours on Solaria-1 or 73 hours real-time; signup needs only a name, email and password with no card, and the API covers 100+ languages with speaker diarization'
regions_en: '[Global] Sign up online with email or Google; no regional limits stated'
conditions_en: Granted automatically to each new account, one grant per account; valid for one year from issue and not renewed; no card needed, and only top-ups require a payment method; usage beyond the credit bills per hour; Enterprise and self-hosted plans are outside this offer.
risk_en: 'The €50 is a one-off credit that expires after a year; the self-serve tier uses your audio for training by default, so switch that off for sensitive recordings; Solaria-3 covers 5 languages only, and more need the pricier Solaria-1; the API pauses without a top-up.'
body_en: 'Gladia is a European speech-to-text API. Its official docs and pricing page state that new accounts get a one-time €50 credit, valid for one year and not renewed: at €0.16 per hour (Solaria-3 async) that is about 312 hours, at €0.27 (Solaria-1) about 185 hours, and at €0.68 (real-time) about 73 hours. Signup asks for first name, last name, email and password only, with no card; the credit sits in a prepaid wallet and you top up only after it runs out. It supports 100+ languages, speaker diarization, custom vocabulary and timestamps, with 25 concurrent async and 30 real-time requests.'
steps_en:
- Sign up at app.gladia.io with email or Google; name, email and password are all it asks, with no card
- Copy the default API key on the API keys page, or create a dedicated key
- Call POST /v2/pre-recorded for async transcription or open a WebSocket for real-time, sending x-gladia-key
- Turn off model training in your profile (self-serve has it on by default) before uploading sensitive audio
- Use the €50 within the year; when it runs out, API access pauses until you top up
source_en: 'Gladia official pricing page FAQ (read 2026-12-02: new accounts get 50€ in free credits valid for one year, roughly 312 hours async on Solaria-3, 185 hours on Solaria-1 or 73 hours real-time; Solaria-3 0.16€/hr, Solaria-1 0.27€/hr, real-time 0.68€/hr; self-serve model training is opt-in by default and can be switched off in the profile) + official Getting started docs (one-time grant, no renewal) + official signup page (first name, last name, work email, password and terms; no card field)'
brand_en: Gladia
---
Gladia 是欧洲团队的语音转写 API。官方写明新账号一次性送 50€，一年内有效、用完不续：按 0.16€/小时（Solaria-3 异步）约 312 小时，Solaria-1 0.27€/小时约 185 小时，实时 0.68€/小时约 73 小时。注册填姓名、邮箱、密码即可，不绑卡；额度放在预付钱包，用完才需充值。支持 100+ 语种、说话人分离、自定义词表与时间戳，异步 25 并发、实时 30 并发。
