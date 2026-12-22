---
title: '[全球]Dahl Inference：新注册送1亿tokens，充值半价$0.01/百万（至11/3021:00UTC）'
url: dahl-inference-100m-tokens
category: ai
link: https://inference.dahl.global/
domain: inference.dahl.global
brand: Dahl Inference
value: 1 亿 tokens（≈$2）+ 充值 5 折
value_num: 2
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: OpenAI 兼容的开源模型推理网关（GLM-5.3-Flash、DeepSeek V4 Flash、MiniMax M2.7）：注册就把 1 亿 tokens 放进账户池，不用邮箱、不用绑卡；11/6–11/30 21:00 UTC 期间充值半价 $0.01/百万 tokens，等于套餐里面的 token 翻倍
regions: '[全球] 网页注册即可，接口OpenAI兼容；额度只用于Dahl自家推理服务'
kyc_level: none
identity_requirement: none
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: '2026-11-30'
conditions: 注册后在/account把池里的tokens分配到API key才能调用，新key初始为0；免费tokens连续7天无请求即失效；注册指纹即密码、不可找回；充值只走卡或加密货币预付、无订阅；半价充值截至2026-11-30 21:00 UTC；额度仅用于Dahl推理服务。
steps:
- 打开 inference.dahl.global 点 Create account，用户名注册并把指纹抄下来存好
- 进 /account › API keys，把池里的 tokens 分配到 key 上
- 设 DAHL_API_KEY 环境变量，用 OpenAI 兼容端点发一次请求验证连通
- 想充值就在 11/30 21:00 UTC 前充，能拿半价；用卡或加密货币均可
- 至少每 7 天发一次请求，别让免费额度被烧掉
risk: '1 亿 tokens 按官方价只值约 $2，是小额尝鲜；免费额度 7 天不发请求就清零；账号没有邮箱找回，指纹丢了就失号；后端是去中心化 GPU 上的独立节点，稳定性与数据处理和一线厂商不同。'
source_url: https://inference.dahl.global/pricing/
source: Dahl 官方定价页（2026-11-22 读取：$0.02/百万、11/6–11/30 21:00 UTC 半价、卡与加密货币套餐）+ 官方文档 Tokens & keys 与 Quickstart（注册送 1 亿 tokens、7 天无请求即失效、新 key 需手动分配）+ linux.do 原帖（2026-11-19）+ AIdeal 核验（2026-11-21 对照官方页）+ awesome-free-ai-coding 探针（2026-11-19 HTTP 200）；2026-11-26 复核：官方 Pricing 页更新至 v1.3（2026-11-24），促销仍写到 2026-11-30 21:00 UTC，充值为 $0.01/百万 tokens（包内翻倍），促销期下单即使付款晚到也按促销价入账；2026-11-27 复核：pricing 页（v1.3，11/24 更新）仍写促销至 2026-11-30 21:00 UTC、$0.01/百万 tokens，免费 tokens 连续 7 天无请求失效
last_verified: '2026-11-30'
verified: true
draft: false
title_en: '[Global] Dahl Inference: 100 million free tokens at signup and half-price top-ups at $0.01 per million (until 30 November 21:00 UTC)'
value_en: 100M tokens (≈$2)
highlight_en: 'An OpenAI-compatible gateway to open models such as GLM-5.3-Flash, DeepSeek V4 Flash and MiniMax M2.7: signup puts 100 million tokens in the account pool with no email and no card. Top-ups cost half price, $0.01 per million tokens, from 6 November until 30 November 21:00 UTC, doubling the tokens each package buys.'
regions_en: '[Global] Register on the web with an OpenAI-compatible API; credit serves Dahl''s own inference only'
conditions_en: Move pool credit to an API key under /account, since new keys start at zero; free tokens expire after seven days idle while topped-up accounts keep theirs; the fingerprint is the password and cannot be recovered; cards or crypto only, without subscriptions; half-price top-ups to 21:00 UTC on 30 November 2026; credit works only on Dahl inference.
risk_en: 'The hundred million tokens are worth only about $2 at list price, so this is a small trial; the free credit is wiped after 7 days without a request; a lost fingerprint means a lost account, as there is no email recovery; the backend runs on independent nodes in a decentralised GPU network.'
body_en: An OpenAI-compatible inference gateway on independently operated nodes of Gonka's decentralised GPU network, with open-weight models such as GLM-5.3-Flash, DeepSeek V4 Flash and MiniMax M2.7. Signup needs only a username and returns a one-time 32-character fingerprint as the password, plus 100 million tokens in an account pool; new keys start at zero, so move pool credit to the key under /account or calls return 402. Billing is prepaid per use at $0.02 per million tokens normally and $0.01 from 6 November to 21:00 UTC on 30 November 2026, doubling the tokens in each pack ($5 buys 250 million, $10 half a billion and $25 1.25 billion), with purchases started in the window honoured even if payment arrives later. Top-ups take cards from $5 to $50 or crypto from $10 to $100, with no subscriptions or auto-renewal. Free credit burns away after seven days without requests unless the account has topped up, and the fingerprint cannot be recovered by email.
steps_en:
- Open inference.dahl.global, create an account and save the fingerprint it shows once
- In /account > API keys, allocate pool tokens to the key
- Export DAHL_API_KEY and make one request against the OpenAI-compatible endpoint to confirm it works
- Top up before 30 November 21:00 UTC to get the half-price rate, by card or crypto
- Send a request at least every seven days so the free tokens do not burn
source_en: 'Dahl official pricing page (read 22 November 2026: $0.02 per million, half price 6-30 November 21:00 UTC, card and crypto packages) + official Tokens & keys and Quickstart docs (100 million signup grant, seven-day idle burn, manual allocation to keys) + linux.do thread (19 November 2026) + AIdeal check against the official page (21 November 2026) + awesome-free-ai-coding probe (19 November 2026, HTTP 200) (re-read 24 November 2026: Terms v2.1 and the Tokens & keys docs still list the 100M signup grant)'
brand_en: Dahl Inference
---
OpenAI兼容的推理网关，后端跑在Gonka去中心化GPU网络上的独立运营节点，模型目录有GLM-5.3-Flash、DeepSeek V4 Flash、MiniMax M2.7等开源权重模型。注册只要用户名，系统给一次性32位指纹当密码，然后把1亿tokens放进账户池——注意新key默认0 tokens，要先去/account把池里的额度分配到key上，否则调用直接402。计费按量预付：常规$0.02/百万tokens，2026-11-06至11-30 21:00 UTC促销价$0.01/百万，所以套餐页上的token数在促销期内翻倍（$5→2.5亿、$10→5亿、$25→12.5亿）；促销期内发起的充值即使付款晚到也按促销价。充值只支持卡（$5–$50）与加密货币（$10–$100），无订阅、不自动续费。免费额度两个坑：连续7天不发任何请求就会被烧掉（有充值记录的账号不受影响）；注册指纹丢了没有邮箱找回。
