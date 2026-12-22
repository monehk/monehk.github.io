---
title: '[全球]LG K-EXAONE 2.5 API免费开放：750B参数/512K上下文/OpenAI兼容'
url: lg-exaone-25-free-api
category: ai
link: https://docs.exaone.ai/
domain: exaone.ai
brand: LG AI Research
value: 免费 API（额度未公布，≈$20/月调用量级）
value_num: 20
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: 注册 EXAONE API Platform 领 Key 即可免费调用 750B 总参数、31B 激活、512K 上下文的 K-EXAONE 2.5，接口兼容 OpenAI，无需绑卡
regions: '[全球] 开发者、创业公司、企业、研究机构均可；注册仅部分国家开放，中国大陆访问受限'
kyc_level: cn_ok_extra
kyc_note: 中国大陆访问受限
start: '2026-11-09'
end: ''
conditions: 需注册EXAONE API Platform账号（注册仅对部分国家/地区开放，可能需要相应网络环境）；免费期限、额度与速率限制官方未公布；模型不支持中文，只支持韩语/英语；输入+生成合计不得超524,288 Token。
steps:
- 打开 docs.exaone.ai 注册账号并完成邮箱验证
- 在控制台创建 API Key
- 把任意 OpenAI 兼容客户端的 Base URL 改为 https://api.exaone.ai/v1，模型名填 k-exaone_v2.5
- 先用小请求验证连通与限速（失败多为地区或配额问题，可看 x-ratelimit-* 响应头）
risk: 「免费」无期限与额度承诺，官方文档没有价格页，随时可能收费或限流；只支持韩语/英语，不适合中文内容生产；中国大陆直连受限，需自备网络条件；技术验证版模型质量与稳定性弱于商用模型，别直接接生产。
source_url: https://www.lgresearch.ai/news/view?seq=755
source: LG AI Research 官方新闻 2026-11-09「K-EXAONE 2.5 API Available for Free」+ 官方 API 文档（上下文 524,288 / OpenAI 兼容，2026-11-19 复核）
last_verified: '2026-11-19'
verified: true
draft: false
title_en: '[Global] LG K-EXAONE 2.5 API open free: 750B parameters / 512K context / OpenAI compatible'
value_en: Free API (quota unpublished, roughly $20/mo of calls)
highlight_en: 'Register on the EXAONE API Platform for a key and call K-EXAONE 2.5 free: 750B total parameters, 31B active, 512K context, an OpenAI-compatible API and no card needed'
regions_en: '[Global] Open to developers, startups, enterprises and research institutes; signup only in some countries, with mainland China restricted'
conditions_en: Register an EXAONE API Platform account (open only in some countries and possibly needing the right network); the free period, allowance and rate limits are unpublished; the model does not support Chinese, only Korean and English; input plus output must stay under 524,288 tokens.
risk_en: '"Free" comes with no promise on duration or quota, there''s no price page, and it can start charging or throttling at any time; Korean and English only, so it''s not for Chinese content; direct access from mainland China is limited; a technical-preview model is weaker and less stable than commercial ones, so don''t put it straight into production.'
body_en: 'LG AI Research announced at Seoul''s NVIDIA AI Day on 9 November 2026 that the K-EXAONE 2.5 API is free: a 750B-parameter technical preview with 31B active, a 524,288-token maximum context counting input plus max_tokens, text only in Korean and English, with tool calling, structured output and streaming. The endpoint is OpenAI-compatible POST /v1/chat/completions under model name k-exaone_v2.5 at https://api.exaone.ai/v1. Register at docs.exaone.ai and create an API key with no card; over-quota requests return 429, rate limits appear in x-ratelimit-* headers, and agreeing to service-improvement use raises the daily limit.'
steps_en:
- Open docs.exaone.ai, register and verify your email
- Create an API key in the console
- Point any OpenAI-compatible client at https://api.exaone.ai/v1 with model k-exaone_v2.5
- Send a small request to check connectivity and limits (failures are usually region or quota; check the x-ratelimit-* headers)
source_en: LG AI Research official news of 2026-11-09 "K-EXAONE 2.5 API Available for Free" + official API docs (524,288 context / OpenAI compatible, rechecked 2026-11-19)
---
LG AI Research于2026-11-09在首尔NVIDIA AI Day宣布K-EXAONE 2.5 API全面免费：750B总参数/31B激活的技术验证版，最大上下文524,288 Token（输入+max_tokens合计），纯文本、仅韩语与英语，支持tool calling、结构化输出与流式；接口为OpenAI兼容的POST /v1/chat/completions，模型名k-exaone_v2.5，Base URL https://api.exaone.ai/v1。到docs.exaone.ai注册并创建API Key即可用，无需绑卡；超配额返回429，速率限制见响应头x-ratelimit-*，同意用于服务改进可提高每日限额。
