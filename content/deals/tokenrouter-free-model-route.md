---
title: '[全球]TokenRouter：DeepSeek V4.1 Flash输入输出$0免费'
url: tokenrouter-free-model-route
category: ai
link: https://www.tokenrouter.com/models/
domain: tokenrouter.com
brand: TokenRouter
value: 免费API（DeepSeek V4.1 Flash $0/百万token）
value_num: 10
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 注册建Key把模型名换成deepseek/deepseek-v4.1-flash-1017-free，输入输出都按$0计费；同组还有stealth/union-alpha与NVIDIA Nemotron两条免费路由，官方未标截止日
regions: '[全球] TokenRouter账号；俄罗斯、伊朗、白俄罗斯、叙利亚、古巴、朝鲜不开放注册'
kyc_level: none
identity_requirement: email
residency_requirement: none
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 注册账号建 Key 即可，免绑卡；俄罗斯、伊朗、白俄罗斯、叙利亚、古巴、朝鲜不开放；免费路由有速率限制，额度与可用模型随时调整；只走 openai 与 openai-response 端点。
steps:
- 在 tokenrouter.com 注册并用邮箱验证，进 Console 生成 API Key
- 把 base_url 设为 https://api.tokenrouter.com/v1（OpenAI 兼容）
- model 填 deepseek/deepseek-v4.1-flash-1017-free
- 调完看 Console 用量页确认计费为 0，避免误用付费模型
risk: 小厂聚合网关，免费路由随时下架或改价；请求经第三方转发，敏感内容别发；免费路由无 SLA、高峰可能限速，别压生产业务；官网另有充值返券活动，别误充。
source_url: https://api.tokenrouter.com/api/pricing
source: TokenRouter官方模型价格API（2026-11-26实读：deepseek/deepseek-v4.1-flash-1017-free、stealth/union-alpha、nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free 三项 model_ratio与model_price均为0、同属default组）+ 官网模型页标注Free Self-hosted Inference + aifree.dev 2026-11-25报道上线
last_verified: '2026-11-26'
verified: true
draft: false
title_en: '[Global] TokenRouter: DeepSeek V4.1 Flash at $0 in and out, plus two more free models, no card'
value_en: Free API (DeepSeek V4.1 Flash at $0 per million tokens)
highlight_en: 'Register, create a key and switch the model name to deepseek/deepseek-v4.1-flash-1017-free: input and output both bill at $0. stealth/union-alpha and NVIDIA Nemotron sit on free routes in the same default group, and the vendor states no end date.'
regions_en: '[Global] A TokenRouter account; sign-ups are not accepted from Russia, Iran, Belarus, Syria, Cuba or North Korea'
conditions_en: Sign up and create a key, no card needed; sign-ups from Russia, Iran, Belarus, Syria, Cuba and North Korea are refused; free routes are rate-limited and the model list can change; only the openai and openai-response endpoints are supported.
risk_en: A small gateway whose free routes can be pulled or repriced at any time; requests pass through a third party, so avoid sensitive content; free routes carry no SLA and may throttle at peak, so keep production traffic off them; the site also sells credit top-ups, so don't top up by mistake.
body_en: 'TokenRouter, PaleBlueDot AI''s OpenAI-compatible gateway, lists a free route for DeepSeek V4.1 Flash: the model id deepseek/deepseek-v4.1-flash-1017-free bills $0 for input and output, and existing accounts only change the model name without a new endpoint or key. stealth/union-alpha and nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free are also zero-priced in the same default group; everything else is metered. The vendor gives no end date, so the route can return to paid pricing at any time.'
steps_en:
- Register at tokenrouter.com, verify the email and create an API key in the console
- Set base_url to https://api.tokenrouter.com/v1 (OpenAI compatible)
- Set the model to deepseek/deepseek-v4.1-flash-1017-free
- Check the console usage page after the first calls to confirm the billing is zero
source_en: 'TokenRouter official pricing API read 2026-11-26: deepseek/deepseek-v4.1-flash-1017-free, stealth/union-alpha and nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free all report model_ratio and model_price of 0 in the default group, the model page marks the first as Free Self-hosted Inference, and aifree.dev reported the launch on 2026-11-25'
---
TokenRouter（PaleBlueDot AI 的聚合网关，OpenAI 兼容）把 DeepSeek V4.1 Flash 的免费路由挂了出来：模型名 deepseek/deepseek-v4.1-flash-1017-free，输入输出都按 $0 计费，老账号不用换 endpoint 和 Key，改模型名即可。同属 default 组的还有 stealth/union-alpha 与 nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free 两条免费路由，其余模型按量付费。官方未标截止日，随时可能恢复收费。
