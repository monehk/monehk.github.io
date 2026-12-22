---
title: '[全球/中国区]Agnes AI Flash全系$0：文本+图片+视频免费API（OpenAI兼容）'
url: agnes-ai-flash-free-api
category: ai
link: https://www.agnes-ai.com/en/docs/pricing
domain: agnes-ai.com
brand: Agnes AI
value: 文本 / 图片 / 视频 Flash 模型全 $0（原价 $0.05–$0.15/百万 tokens、$10/千张）
value_num: 10
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 新加坡 Sapiens AI 的 Agnes AI，把 agnes-2.5-flash、agnes-3.0-flash、三代图片 Flash 和 agnes-video-2.5-flash 的输入输出全部标成 $0，中国站同价 ¥0，注册即用、免绑卡
regions: '[全球/中国站] 国际站按USD、中国站¥0；注册即可，无卡要求，速率受限'
kyc_level: none
start: ''
end: ''
conditions: 注册账号并创建API Key；免绑卡；免费档只受每分钟请求数限制、不公布每日额度；视频$0为限时促销，文本/图片Flash目前标为长期$0；Agent Plan与Token Plan套餐额度不享受模型级免费。
steps:
- 在 agnes-ai.com 注册账号（中国站同价）
- 控制台创建免费 API Key，记下 base_url
- 按 OpenAI 兼容格式调用 agnes-2.5-flash / agnes-3.0-flash / agnes-image-*-flash / agnes-video-2.5-flash
- 在控制台看 RPM 与用量，超限就等下一分钟
risk: 免费靠 RPM 限流兜底，官方写明「限制随时可能调整」；视频 $0 是限时促销，随时收口；官方未公布结束日，别把免费当 SLA 写进生产；免费 Key 的池子和付费池分开，付费套餐额度不一定能给免费模型用。 旧教程里的agnes-2.5-flash已退役，调用会报模型不存在。
source_url: https://aifree.dev/offer/agnes-ai-free-api
source: Agnes AI 官方定价页与 FAQ（2026-11-20 核对）+ aifree.dev 免费 API 条目（2026-11-06 人工核验 / 11-19 复查）+ X 中文羊毛日报 2026-11-19 提及
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global / China site] Agnes AI Flash models at $0: free text, image and video API (OpenAI compatible)'
value_en: Text, image and video Flash models all $0 (list price $0.05–$0.15 per million tokens, $10 per 1,000 images)
highlight_en: Singapore's Sapiens AI lists agnes-2.5-flash, agnes-3.0-flash, three image Flash models and agnes-video-2.5-flash at $0 for input and output, with the China site also at ¥0. Sign up, no card needed.
regions_en: '[Global / China site] USD pricing internationally, ¥0 on the China site; signup only, no card but rate limited'
conditions_en: Register and create an API key; no card; the free tier is limited only by requests per minute with no published daily quota; video at $0 is promotional while text and image Flash are listed as long-term free; Agent and Token plan quotas do not get model-level free use.
risk_en: Free access is gated by RPM limits that the provider says may change, so do not build a production SLA on it. Free video is a limited-time promotion that can close without notice. The provider publishes no end date. Free and paid keys use separate pools.
body_en: The official price page checked on 20 November 2026 shows $0 Angel User Trial pricing for cached input, input and output on agnes-2.5-flash and agnes-3.0-flash (list prices $0.005, $0.05 and $0.15 per million tokens); images from agnes-image-2.0-flash, 2.1-flash and 2.5-flash are $0 for 1K-4K output and reference images from the fourth onward (list $10-$24 per 1,000); and video from agnes-video-2.5-flash is $0 per second at 720P (list $0.025). agnes-video-2.5 and agnes-2.5-pro still charge. The API is OpenAI-compatible with a key from a registered account, about 512K of text context, tool calls and image input; the FAQ calls the core models free long-term with RPM limits only, and free and paid rate pools are separate. Measured limits are roughly 10-20 RPM for text, 1-20 for images and 1 for video, whose $0 price is a time-limited promotion.
steps_en:
- Register at agnes-ai.com (the China site is also ¥0)
- Create a free API key in the console and note the base_url
- Call agnes-2.5-flash, agnes-3.0-flash, agnes-image-*-flash or agnes-video-2.5-flash with OpenAI-compatible requests
- Watch RPM and usage in the console and wait out the minute when limited
source_en: Agnes AI official pricing page and FAQ (checked 2026-11-20) + aifree.dev free-API listing (human verified 2026-11-06, rechecked 2026-11-19) + Chinese X deal digest 2026-11-19
---
官方定价页（2026-11-20核对）：agnes-2.5-flash与agnes-3.0-flash的缓存输入、输入、输出三档「Angel User Trial Price」全部$0（列表价$0.005/$0.05/$0.15每百万tokens）；图片agnes-image-2.0/2.1/2.5-flash的1K–4K输出与第4张起参考图也全$0（列表价$10–$24/千张）；视频agnes-video-2.5-flash的720P输出按秒$0（列表价$0.025/秒）。agnes-video-2.5与agnes-2.5-pro仍付费。接口OpenAI兼容，注册建Key即调，文本上下文约512K、支持工具调用与图片输入；FAQ称核心模型长期免费、只受RPM限制，免费Key与付费Token Plan限流池独立；已核验：文本约10–20 RPM、图片1–20 RPM、视频1 RPM（视频$0为限时促销）。2026-12-03复核：agnes-2.5-flash已于2026-11-30退役，免费档改由agnes-3.0-flash承接，图片与视频Flash仍标$0；免费用户RPM为动态值，以控制台为准。
