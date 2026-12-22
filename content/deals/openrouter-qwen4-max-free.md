---
title: '[全球]OpenRouter免费旗舰模型：Qwen4-Max/Hy4 Flash（100万上下文，$0API）'
url: openrouter-qwen4-max-free
category: ai
link: https://openrouter.ai/qwen/qwen4-max:free
domain: openrouter.ai
brand: OpenRouter
value: 免费 API（1M 上下文）
value_num: 15
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 阿里 Qwen4-Max（11/16 发布）与腾讯 Hy4 Flash 在 OpenRouter 上以 :free 端点开放，输入输出 $0，1M 上下文，限速调用
regions: '[全球] OpenRouter账号可用；免费端点有速率限制，Qwen4-Max暂不支持EU区内路由'
kyc_level: none
start: '2026-11-16'
end: ''
conditions: 需OpenRouter账号与API Key；免费端点有请求速率与每日额度限制，额度可能调整；Qwen4-Max暂不支持EU区内路由（EU用户可能被转到区外）；免费端点无SLA，不适合生产。
steps:
- 注册 openrouter.ai 并创建 API Key
- 把 base_url 设为 https://openrouter.ai/api/v1，model 填 qwen/qwen4-max:free 或 tencent/hy4-flash:free
- 按官方速率限制调用（超出会返回 429）
- 需要更高额度时再充值或换付费端点
risk: 免费端点限速、随时可能下架或改为付费；模型输出质量与付费版一致但无可用性保证，别把重要业务压在上面；EU 区内路由不支持，数据出境要自己评估。
source: 'OpenRouter 官方模型页（qwen/qwen4-max:free，标注 Price: Free、1M 上下文、2026-11-16 发布）+ 腾讯 Hy4 Flash 免费端点页'
last_verified: '2026-11-19'
verified: true
draft: false
title_en: '[Global] OpenRouter free flagship models: Qwen4-Max / Hy4 Flash (1M context, $0 API)'
value_en: Free API (1M context)
highlight_en: Alibaba's Qwen4-Max (released 11/16) and Tencent's Hy4 Flash are open on OpenRouter's :free endpoints with $0 input and output, 1M context and rate-limited calls
regions_en: '[Global] Any OpenRouter account; free endpoints are rate-limited and Qwen4-Max does not yet route inside the EU'
conditions_en: An OpenRouter account and API key; free endpoints carry request and daily limits that may change; Qwen4-Max does not yet route inside the EU, so EU users may be sent outside; free endpoints have no SLA and are not for production.
risk_en: Free endpoints are throttled and can be withdrawn or turned paid at any time; output quality matches the paid versions but availability is not guaranteed, so don't put important work on them; no EU routing, so assess data leaving the region yourself.
body_en: 'OpenRouter has put two new flagships on free endpoints: Alibaba''s Qwen4-Max (qwen/qwen4-max:free, 1M context, text, image and video input, tool calls and structured output, reasoning on by default) and Tencent''s Hy4 Flash (tencent/hy4-flash:free, 1M context, reads images). Both cost $0 for prompts and completions and work with an API key from a registered account, subject to official rate limits.'
steps_en:
- Register at openrouter.ai and create an API key
- Set base_url to https://openrouter.ai/api/v1 and the model to qwen/qwen4-max:free or tencent/hy4-flash:free
- Call within the official rate limits (exceeding them returns 429)
- Top up or switch to a paid endpoint if you need more
source_en: 'OpenRouter official model page (qwen/qwen4-max:free, Price: Free, 1M context, released 2026-11-16) + Tencent Hy4 Flash free endpoint page'
---
OpenRouter把两款新旗舰放进免费端点：阿里的Qwen4-Max（qwen/qwen4-max:free，1M上下文，支持文本/图片/视频输入、工具调用与结构化输出，默认开启reasoning）和腾讯的Hy4 Flash（tencent/hy4-flash:free，1M上下文、可读图）。prompt与completion价格都是0，注册建API Key即可用，免费端点按官方速率限制调用。
