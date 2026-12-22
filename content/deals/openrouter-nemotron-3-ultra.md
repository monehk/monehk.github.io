---
title: '[全球]OpenRouter免费Nemotron 3 Ultra：550B MoE、100万上下文、$0'
url: openrouter-nemotron-3-ultra
category: ai
link: https://openrouter.ai/nvidia/nemotron-3-ultra-550b-a55b:free
domain: openrouter.ai
brand: OpenRouter
brand_en: OpenRouter
value: 免费调用（$0，1M上下文）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 'NVIDIA Nemotron 3 Ultra（550B总参/55B激活）在OpenRouter以:free端点开放：输入输出$0、1M上下文、单次输出上限65,536，免费只有NVIDIA一家provider'
regions: '[全球] 有OpenRouter账号即可；免费端点仅NVIDIA提供，不支持EU区内路由'
kyc_level: none
identity_requirement: email
residency_requirement: none
phone_requirement: none
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: '需OpenRouter账号与API Key，模型填 nvidia/nemotron-3-ultra-550b-a55b:free；免费限速20次/分、50次/天，累计充值满$10后1,000次/天；不支持EU区内路由。'
steps:
- 注册 openrouter.ai 并创建 API Key
- 把 base_url 设为 https://openrouter.ai/api/v1，model 填 nvidia/nemotron-3-ultra-550b-a55b:free
- 按免费限额调用（20次/分、50次/天，超出返回429）
- 需要更多日额度时累计充值满$10（升到1,000次/天），或改用付费端点
risk: '免费端点只有 NVIDIA 一家，官方横幅写明不要上传机密或个人数据，使用会被记录并用于改进 NVIDIA 产品；单次输出上限 65,536 tokens；免费端点随时可能下架或转付费。'
source_url: https://openrouter.ai/nvidia/nemotron-3-ultra-550b-a55b:free
source: 'OpenRouter官方模型页 nvidia/nemotron-3-ultra-550b-a55b:free（Price Free、1M上下文、max_completion 65,536，endpoints只列NVIDIA一家）+ 页内免费端点横幅原文（不得上传机密/个人数据、使用被记录用于改进NVIDIA产品、不关联身份或持久标识）+ OpenRouter限额文档（免费变体20次/分；累计购买不足10 credits为50次/天，满10为1,000次/天）+ OpenRouter endpoints API（付费端点输入$0.25–0.75、输出$1.20–3.30，上下文262,144）'
last_verified: '2026-12-11'
verified: true
draft: false
meta_desc: 'OpenRouter把NVIDIA Nemotron 3 Ultra放进:free端点：输入输出$0、1M上下文、单次输出65,536，免费限速20次/分、50次/天。'
title_en: 'OpenRouter Nemotron 3 Ultra free: 1M context, $0'
value_en: 'Free calls ($0, 1M context)'
highlight_en: 'NVIDIA Nemotron 3 Ultra (550B total, 55B active) is open on OpenRouter via a :free endpoint: $0 in and out, 1M context, 65,536 output cap, and NVIDIA as the only free provider'
regions_en: '[Global] Any OpenRouter account; the free endpoint is served by NVIDIA only and has no EU in-region routing'
conditions_en: 'An OpenRouter account and API key, with the model set to nvidia/nemotron-3-ultra-550b-a55b:free; the free endpoint allows 20 requests per minute and 50 per day, rising to 1,000 per day once the account has purchased $10 of credit; no EU in-region routing.'
risk_en: 'Only NVIDIA serves the free endpoint, and its banner says not to upload confidential or personal data because use is logged to improve NVIDIA products; output is capped at 65,536 tokens per call; the endpoint may be delisted or become paid at any time.'
body_en: |
  Nemotron 3 Ultra is NVIDIA's open reasoning and orchestration model, with 550B total parameters and 55B active in a hybrid Transformer-Mamba mixture-of-experts, text in and out, and a 1M-token context; OpenRouter lists it on a :free endpoint at $0 for prompts and completions, with NVIDIA as the only free provider, a 65,536-token cap per completion and a limit of 20 requests a minute and 50 a day unless the account has bought $10 of credit in total, which raises the daily cap to 1,000; three sibling free endpoints are open too, nemotron-3.5-super-vl:free, nemotron-3.5-lightning:free and nemotron-3-nano-omni-30b-a3b-reasoning:free, the last with a 256K context rather than 1M, while paid endpoints run from $0.25 to $0.75 per million input tokens and $1.20 to $3.30 per million output tokens, and the free banner asks you not to upload confidential or personal data and notes that sessions are logged to improve NVIDIA products without being tied to your identity.
steps_en:
- Register at openrouter.ai and create an API key
- Set base_url to https://openrouter.ai/api/v1 and the model to nvidia/nemotron-3-ultra-550b-a55b:free
- Call within the free limits (20 per minute, 50 per day, 429 when exceeded)
- Top up $10 in total for 1,000 requests a day, or switch to a paid endpoint
source_en: 'OpenRouter model page nvidia/nemotron-3-ultra-550b-a55b:free (Price Free, 1M context, max_completion 65,536, endpoints listing NVIDIA only) + the free-endpoint banner on that page (no confidential or personal data, use logged to improve NVIDIA products, not linked to identity or a persistent identifier) + the OpenRouter limits documentation (free variants 20 requests per minute; fewer than 10 credits purchased 50 per day, 10 or more 1,000 per day) + the OpenRouter endpoints API (paid endpoints $0.25-0.75 input and $1.20-3.30 output, 262,144 context)'
meta_desc_en: 'OpenRouter lists NVIDIA Nemotron 3 Ultra on a :free endpoint: $0 in and out, 1M context, 65,536 output, throttled to 20 requests a minute and 50 a day.'
---

NVIDIA Nemotron 3 Ultra 是开放的前沿推理与编排模型：550B 总参数、55B 激活的混合 Transformer-Mamba MoE，文本输入输出，上下文 1M；OpenRouter 把它放在 :free 端点上，prompt 与 completion 都是 $0，免费只有 NVIDIA 一家 provider，单次输出上限 65,536 tokens，限速 20 次/分钟、50 次/天（账号累计充值不足 $10 时），累计满 $10 后升到 1,000 次/天；同批还有三个 $0 变体 nemotron-3.5-super-vl:free、nemotron-3.5-lightning:free、nemotron-3-nano-omni-30b-a3b-reasoning:free（最后这个是 256K 上下文，不是 1M），付费端点按 provider 报价输入 $0.25–0.75、输出 $1.20–3.30/百万 token，免费端点横幅要求别上传机密或个人数据，并说明会话会被记录用于改进 NVIDIA 产品、但不关联身份。
