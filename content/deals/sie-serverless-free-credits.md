---
title: '[全球]Superlinked SIE Serverless：新账号送$20额度免绑卡，团队可再申请$500'
url: sie-serverless-free-credits
category: ai
link: https://superlinked.com/serverless
domain: superlinked.com
brand: Superlinked
value: $20注册额度（免绑卡）+可申请$500启动额度
value_num: 20
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: 任务专用小模型托管推理：新账号$20额度免绑卡，约合5.3亿embedding Token或1,000万生成Token；团队另可申请$500启动额度，同一套调用可直接迁到自建集群
regions: '[全球] 控制台OAuth登录即可；官网未列地区限制'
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
conditions: 控制台OAuth登录即得$20，免绑卡；$500启动额度需在控制台提申请、官方未公布审核标准；额度一次性，用完后按用量续费。
steps:
- 打开console.superlinked.com，用OAuth登录（账号注册即到账$20，无需卡）
- 在控制台复制API Key，用pip装sie-sdk后发一次encode请求
- 要额度就在控制台提交$500启动额度的申请并写明用途
- 按任务换模型（OCR/嵌入/重排等），超额度后才开始按量计费
risk: 官方未公布$20与$500额度的有效期和适用地区；$500需人工审核，标准与名额未公开；超额按用量计费，跑批量任务前先设预算；官方基准是自家跑分，小模型在复杂推理上不如大模型；中国大陆直连待核实。
source_url: https://superlinked.com/blog/launch
source: Superlinked官方发布博客（2026-10-16：新账号$20免绑卡、团队可在控制台申请$500启动额度）+ 官方About页与quickstart（2026-11-24实读：OAuth注册即到账、$20覆盖5.3亿embedding Token / 5万页文档解析 / 1,000万生成Token、开源引擎Apache-2.0）
last_verified: '2026-11-24'
verified: true
draft: false
title_en: '[Global] Superlinked SIE Serverless: $20 in credits for a new account with no card, and teams can apply for $500 more'
value_en: $20 signup credits (no card) plus $500 launch credits by application
highlight_en: 'Managed inference for small task-specific models: a new account gets $20 with no card, about 530 million embedding tokens or 10 million generated tokens, and teams can apply for $500 in launch credits; the same calls can move to a self-hosted cluster'
regions_en: '[Global] Sign in to the console with OAuth; the site lists no country restriction'
conditions_en: Sign in to the console with OAuth to get the $20 with no card; the $500 launch credits need an application in the console and the vendor publishes no review criteria; credits are one-off and usage is billed once they run out.
risk_en: The vendor publishes neither the expiry nor the eligible countries for the $20 and $500 credits; the $500 needs manual review with unpublished criteria and volume; usage is billed after the credits, so set a budget before batch jobs; the published benchmarks are the vendor's own, and small models trail large ones on complex reasoning; direct access from mainland China is unconfirmed.
body_en: SIE Serverless hosts more than 20 small task-specific models, covering OCR, document-to-Markdown, reranking, sparse and multi-vector embeddings, classification, field extraction, speech to text and PII redaction, behind one API. The official launch post says a new account gets $20 with no card, worth about 530 million embedding tokens, 50,000 pages of document parsing or 10 million generated tokens, and teams can apply for $500 more in launch credits from the console. SDKs exist for Python and TypeScript along with an OpenAI-compatible endpoint and integrations for LangChain, LlamaIndex and CrewAI, and the same calls move unchanged to a self-hosted SIE Cluster; the engine is open source under Apache-2.0 and self-hosting carries no licence fee.
steps_en:
- Open console.superlinked.com and sign in with OAuth, which registers the account with $20 and needs no card
- Copy an API key, install sie-sdk and send one encode request
- Apply for the $500 launch credits in the console and describe what you are building
- Switch models per task (OCR, embeddings, reranking) and note that usage is billed only after the credits run out
source_en: 'Superlinked official launch post (16 October 2026: $20 for a new account with no card, teams can apply for $500 launch credits in the console) + the official About page and quickstart (read 2026-11-24: OAuth signup credits the account, $20 covers 530 million embedding tokens, 50,000 pages of parsing or 10 million generated tokens, engine open source under Apache-2.0)'
brand_en: Superlinked
---
SIE Serverless把20多种小而专的模型（OCR、文档转Markdown、重排、稀疏与多向量嵌入、分类、抽取、语音转写、PII脱敏等）做成托管API。官方博客写明新账号送$20、免绑卡，约等于5.3亿embedding Token、5万页文档解析或1,000万生成Token；团队还可在控制台申请拿$500启动额度。SDK有Python与TypeScript，另有OpenAI兼容端点及LangChain/LlamaIndex/CrewAI等集成，同一套调用可原样迁到自建SIE Cluster；开源引擎Apache-2.0，自托管免许可费。
