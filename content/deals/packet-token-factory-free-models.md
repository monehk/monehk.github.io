---
title: '[全球]Packet.ai Token Factory开放权重模型API全免费至2026-12-16：DeepSeek V4.1 Flash等3款，免绑卡'
url: packet-token-factory-free-models
category: ai
link: https://packet.ai/token-factory
domain: packet.ai
brand: Packet.ai
value: 3款开放权重模型token全免（约1个月）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: OpenAI兼容端点，改个base_url就能接现有代码：免费期内输入与输出token都按$0计，只需邮箱/Google加一次短信验证，不绑卡
regions: '[全球] 邮箱或Google账号注册；需可收短信的手机号验证，不绑卡'
kyc_level: none
identity_requirement: phone
residency_requirement: none
phone_requirement: any_number
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: '2026-12-16'
conditions: 用邮箱或Google账号在dash.packet.ai注册，并完成一次手机短信验证（未验证不能调用）；免费期至2026-12-16，之后自动转按量计费；官方未公布免费档速率限制；模型名单与model ID以控制台Serverless页为准。
steps:
- 在dash.packet.ai用邮箱或Google注册并完成短信验证
- 到Serverless模型页复制model ID，创建API Key
- 把OpenAI SDK的base_url改成https://api.packet.ai/v1并填入Key
- 用/chat/completions发一条测试请求，确认返回usage后正常使用
- 12-16前留意转计费，不想付费就删Key
risk: 免费期一过自动按量计费，费用从账户钱包扣；官方未公布速率上限，高峰期可能限流；DeepSeek用的是NVIDIA 4bit构建（NVFP4），与官方版数值可能不完全一致；平台处于上线初期，模型名单随时调整（Kimi K3仅为预告）。
source_url: https://packet.ai/blog/openai-compatible-api-quickstart-token-factory
source: Packet.ai官方Token Factory页（2026-11-26实读：三款模型DeepSeek V4.1 Flash NVFP4/MiniMax M3.1 Flash/Qwen2.5 1.5B Instruct、页内标注「Free at launch (one month)」）+ 官方博客2026-11-24《OpenAI-compatible API quickstart》（写明输入输出token免费至2026-12-16、$0计费、免绑卡仅需短信验证、之后各档价格）
last_verified: '2026-11-26'
verified: true
draft: false
title_en: '[Global] Packet.ai Token Factory: open-weight model API free until Dec 16 (DeepSeek V4.1 Flash and 2 more, no card)'
value_en: Free tokens
highlight_en: 'OpenAI-compatible endpoint, so you only change base_url in your existing code: input and output tokens cost $0 during the free window, with just an email or Google account plus one SMS check and no card.'
regions_en: '[Global] Sign up with an email or Google account; one SMS verification from a phone number, no card'
conditions_en: Register at dash.packet.ai with an email address or Google account and complete one SMS phone verification, because unverified accounts cannot send requests. The free window ends on 16 December 2026 and billing starts automatically after that. No public rate limit has been published for the free tier, and the model list and model IDs follow the Serverless page in the console.
risk_en: Billing starts automatically when the free window ends and is charged to the account wallet. No rate limit is published, so requests can be throttled at peak times. DeepSeek runs as NVIDIA's 4-bit NVFP4 build, so results may differ slightly from the official release. The platform is newly launched and the model list can change; Kimi K3 is only announced.
body_en: 'Packet.ai''s managed inference service, Token Factory, serves open-weight models behind one OpenAI-compatible endpoint: point base_url at api.packet.ai/v1, use your own key and your existing OpenAI SDK keeps working, with the same parameters for streaming, JSON mode and tool calling. Three models are live: DeepSeek V4.1 Flash (1M context, image input), MiniMax M3.1 Flash (1M context, image and video input) and Qwen2.5 1.5B Instruct (32K). Input and output tokens are billed at $0 until 16 December 2026; after that each model is metered separately, DeepSeek V4.1 Flash at $0.23 in and $0.85 out per million tokens, MiniMax M3.1 Flash at $0.15 and $0.60, and Qwen2.5 1.5B at $0.10 each.'
steps_en:
- Register at dash.packet.ai with an email address or Google account and verify your phone
- Copy a model ID from the Serverless models page and create an API key
- Set the OpenAI SDK base_url to https://api.packet.ai/v1 and pass the key
- Send one chat completion request and check that the usage block comes back
- Watch for the switch to paid billing before 16 December; delete the key if you do not want to pay
source_en: Packet.ai official Token Factory page read on 26 November 2026 (three models, DeepSeek V4.1 Flash NVFP4, MiniMax M3.1 Flash and Qwen2.5 1.5B Instruct, page states free at launch for one month) plus the official blog post of 24 November 2026 (input and output tokens free until 16 December 2026, no card, SMS verification only, per-model prices afterwards)
---
Packet.ai的托管推理服务Token Factory把开放权重模型放在一个OpenAI兼容端点上：base_url改成api.packet.ai/v1、换上自己的Key即可沿用现有OpenAI SDK，流式输出、JSON模式与tool calling参数一致。当前上线DeepSeek V4.1 Flash（1M上下文、支持图像输入）、MiniMax M3.1 Flash（1M上下文、支持图与视频）、Qwen2.5 1.5B Instruct（32K）三款，输入输出token均按$0计费到2026-12-16；之后按模型分别计价，DeepSeek V4.1 Flash为$0.23输入/$0.85输出每百万token，MiniMax M3.1 Flash为$0.15/$0.60，Qwen2.5 1.5B为$0.10/$0.10。
