---
title: '[全球]Voyage AI新号送2亿tokens：voyage-4与rerank-3同额免费'
url: voyage-ai-200m-free-embedding-tokens
category: ai
link: https://docs.voyageai.com/docs/pricing
domain: voyageai.com
brand: Voyage AI
value: ≈$12–24（2亿tokens按voyage-4 $0.06–0.12/百万折算）
value_num: 24
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: 每个账号前2亿tokens免费，覆盖voyage-4-large/4/4-lite、context-4、code-4与rerank-3，多模态另有2亿文本tokens+1500亿像素免费；建向量库、RAG检索不用先掏钱
regions: '[全球] Voyage AI官网注册即可，按账号计（不是按模型各发一份）；纯API，无地区限制'
kyc_level: none
identity_requirement: email
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 需注册账号并创建API Key；免费额度按账号累计、用完即转按量计费，不按月重置；只做embedding与rerank，不含生成式对话；是否需绑卡以控制台实际流程为准。
steps:
- 到 voyageai.com 用邮箱或GitHub注册，创建API Key
- pip install voyageai，用 voyage-4 或 voyage-4-lite 调 embed() 建向量
- 检索重排再加 rerank-3；在用量页确认还剩多少免费tokens
risk: 免费额度一次性、不重置，跑大规模索引很容易用完；超出自动按量计费，需自己设预算；嵌入模型不能当对话模型用；暂无社区实测DP，实际限速与是否要绑卡以控制台为准。
source_url: https://docs.voyageai.com/docs/pricing
source: Voyage AI 官方 Pricing 文档 2026-12-01 实读（voyage-4-large/4/4-lite/context-4/code-4 各 200M free tokens、finance-2 与 law-2 各 50M；多模态 3.5/3 另 200M 文本 tokens＋150B 像素；rerank-3/3-lite 各 200M；Batch API 不适用免费额度；旧型号无免费额度）
last_verified: '2026-12-01'
verified: true
draft: false
title_en: '[Global] Voyage AI: 200M free embedding tokens per account (voyage-4 family and rerank-3)'
value_en: About $12-24 (200M tokens at voyage-4's $0.06-0.12 per million)
highlight_en: Every account gets its first 200 million tokens free across voyage-4-large/4/4-lite, context-4, code-4 and rerank-3, plus 200M text tokens and 150B pixels on the multimodal models; build a vector store or RAG pipeline before paying anything
regions_en: '[Global] Sign up on voyageai.com; the allowance is per account, not per model; API only, no regional limits'
conditions_en: Register and create an API key; the allowance is cumulative per account and does not reset monthly; embeddings and reranking only, no generative chat; whether a card is required depends on the console flow.
risk_en: The free allowance is one-time, so a large index can burn through it; overage bills automatically, so set a budget; embedding models cannot answer questions; no community DP yet on rate limits or card requirements.
body_en: Voyage AI's pricing page states the first 200 million tokens are free for every account on voyage-4-large, voyage-4, voyage-4-lite, voyage-context-4 and voyage-code-4; voyage-finance-2 and voyage-law-2 get 50 million. The multimodal voyage-multimodal-3/3.5 models add 200M text tokens and 150B pixels free, and rerank-3/rerank-3-lite also start with 200M free tokens. Past that you pay per token ($0.02 for lite, $0.06 for voyage-4, $0.12 for 4-large per million). These are embedding and reranking models for RAG, semantic search and deduplication, not chat models.
steps_en:
- Sign up at voyageai.com and create an API key
- pip install voyageai and call embed() with voyage-4 or voyage-4-lite
- Add rerank-3 for search quality, and watch remaining free tokens in the usage page
source_en: 'Voyage AI official pricing page (read 2026-11-28: first 200M tokens free per account on the voyage-4 family, 50M on finance-2/law-2, 200M text tokens plus 150B pixels on multimodal, 200M on rerank-3) + X @vanedotai 2026-11-28'
brand_en: Voyage AI
---
Voyage AI官方定价页写明：每个账号前2亿tokens免费，覆盖voyage-4-large、voyage-4、voyage-4-lite、voyage-context-4与voyage-code-4；voyage-finance-2、voyage-law-2为前5,000万tokens免费。多模态voyage-multimodal-3/3.5另有前2亿文本tokens+1,500亿像素免费，rerank-3与rerank-3-lite同样是前2亿tokens免费。超出后按量计费（voyage-4-lite $0.02、voyage-4 $0.06、4-large $0.12每百万tokens），嵌入用于RAG、语义检索、去重聚类，不是对话模型。
