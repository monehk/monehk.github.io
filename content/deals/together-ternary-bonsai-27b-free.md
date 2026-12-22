---
title: '[全球]Together AI：Ternary Bonsai 27B输入输出全免费，262K上下文+视觉'
url: together-ternary-bonsai-27b-free
category: ai
link: https://www.together.ai/models/prism-ml-ternary-bonsai-27b
domain: together.ai
brand: Together AI
value: $0（输入与输出均0，27B级推理模型）
value_num: 10
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 官方模型页与定价页都写明输入 $0、输出 $0、缓存输入 $0：PrismML把Qwen3.6 27B压成三元权重（1.71 bit/权重，体积约FP16的1/9.4），仍保留95%精度、262K上下文并支持图片输入与JSON模式。
regions: '[全球] Together AI账号+API Key即可调用Serverless端点；官方未公布速率限制、免费次数上限与地区限制'
kyc_level: none
start: ''
end: ''
conditions: 注册Together AI账号并创建API Key（端点 Prism-ML/Ternary-Bonsai-27B）；用OpenAI兼容的 /v1/chat/completions 调用；官方未写免费次数上限、限流与结束日期，随时可能调整。
steps:
- 在 together.ai 注册并创建API Key
- 把请求发到 https://api.together.ai/v1/chat/completions，model填 Prism-ML/Ternary-Bonsai-27B
- 长文档/代码库直接吃262K上下文，需要结构化输出时开JSON模式
- 上线前先压测免费档的限流，重要任务留付费模型兜底
risk: 免费价没有写截止日、免费次数与速率上限，平台可随时调整或下架；三元量化相对FP16仍掉约5%质量，复杂数学与超长链推理先自己验；免费Serverless共享算力，高峰排队；别把免费档放在生产关键路径上。
source_url: https://www.together.ai/pricing
source: Together AI官方模型页（2026-11-24实读：输入Free/1M、输出Free/1M、262K上下文、视觉+JSON、端点Prism-ML/Ternary-Bonsai-27B、2026-07-14发布、Serverless 99.9% SLA）+ 官方定价页Serverless表（Ternary Bonsai 27B 输入Free、输出Free、缓存Free）
last_verified: '2026-11-24'
verified: true
draft: false
title_en: '[Global] Together AI: Ternary Bonsai 27B free for input and output, 262K context with vision'
value_en: $0 (free input and output for a 27B-class reasoning model)
highlight_en: 'The model page and the pricing table both list input, cached input and output at $0: PrismML squeezed Qwen3.6 27B into ternary weights (1.71 bits per weight, about 9.4x smaller than FP16) while keeping 95% of quality, a 262K context, image input and JSON mode.'
regions_en: '[Global] A Together AI account and API key are enough to call the serverless endpoint; the vendor publishes no rate limit, free quota or regional restriction'
conditions_en: Create a Together AI account and API key (endpoint Prism-ML/Ternary-Bonsai-27B) and call it through the OpenAI-compatible /v1/chat/completions route; the vendor publishes no free quota, rate limit or end date, so terms can change.
risk_en: The free price comes with no end date, quota or rate limit published, so the platform can change or withdraw it; ternary quantisation still loses about 5% quality, so verify complex maths and long chains yourself; free serverless capacity is shared and queues at peak; do not put the free tier on a critical production path.
body_en: 'Together AI serves PrismML''s Ternary Bonsai 27B on serverless inference with input, cached input and output all priced Free under the model ID Prism-ML/Ternary-Bonsai-27B. It is a ternary low-bit build of Qwen3.6 27B: every language weight takes one of three values with an FP16 scale per group of 128, measuring 1.71 bits per weight and roughly 9.4x smaller than FP16, and it claims 95% of the original quality (80.49 average over 15 thinking-mode benchmarks, with MATH-500 99.20, AIME 2025 90.84 and HumanEval+ 93.90). It carries a 262K context, a 4-bit vision tower for images and documents, JSON mode and tool calling, with recommended temperature 0.7, top_p 0.95 and top_k 20. Other models on the same platform are billed by usage (GLM-5.3 at $1.40 per million input tokens).'
steps_en:
- Sign up at together.ai and create an API key
- Send requests to https://api.together.ai/v1/chat/completions with model Prism-ML/Ternary-Bonsai-27B
- Load long documents or repositories straight into the 262K context and turn on JSON mode for structured output
- Test the free tier's rate limit before relying on it and keep a paid model as a fallback
source_en: 'Together AI official model page (read 2026-11-24: Free input and output per 1M tokens, 262K context, vision and JSON, endpoint Prism-ML/Ternary-Bonsai-27B, released 2026-07-14, 99.9% SLA serverless) + the serverless table on the official pricing page (Ternary Bonsai 27B input Free, output Free, cached Free)'
brand_en: Together AI
---
Together AI把PrismML的Ternary Bonsai 27B挂在Serverless推理上，输入、缓存输入与输出价格全部标为Free，模型ID Prism-ML/Ternary-Bonsai-27B。它是Qwen3.6 27B的三元低比特版本：每个语言权重只取三种值、每组128个权重配一个FP16缩放，实测1.71 bit/权重、比FP16小约9.4倍，声称保留95%原精度（15项思考模式基准均分80.49；MATH-500 99.20、AIME 2025 90.84、HumanEval+ 93.90）。262K上下文、4-bit视觉塔支持图片与文档输入，带JSON模式与工具调用，推荐temperature 0.7、top_p 0.95、top_k 20。同站其它模型按量收费（GLM-5.3 $1.40/百万输入）。
