---
title: '[全球]OpenRouter免费跑INTELLECT-4：284B MoE、1M上下文的开源旗舰'
url: openrouter-intellect-4-free
category: ai
link: https://openrouter.ai/prime-intellect/intellect-4:free
domain: openrouter.ai
brand: OpenRouter
value: 免费 API（INTELLECT-4，284B MoE）
value_num: 5
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: Prime Intellect 的 INTELLECT-4 在 OpenRouter 上以 :free 版本免费开放：284B 参数 MoE、13B 激活，1M token 上下文，支持 low/high/max 三档推理强度，面向长跑 Agent 任务，能自己写 Python 调工具、压缩上下文、派子 Agent。2026-12-19 发布。
regions: '[全球] OpenRouter 页面注明「Not currently available through EU in-region routing」，欧盟区内路由暂不支持，其余地区未写限制'
kyc_level: none
identity_requirement: email
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 注册 OpenRouter 账号即可调用 :free 版本，不用绑卡；免费版只有一家 provider 在供，OpenRouter 不做路由；免费端点受 OpenRouter 速率限制约束，页面指向其 rate limit 文档，具体数字没写在这一页，高峰期可能排队；模型 2026-12-19 才发布，权重和行为还在早期。
steps:
- 注册 OpenRouter 账号，在模型页搜 prime-intellect/intellect-4:free
- 建一个 API key，把 model 名填成 prime-intellect/intellect-4:free
- 需要更强推理时把 reasoning effort 设成 high 或 max
- 长任务里让它用 Python kernel 调工具、压缩上下文，跑多步 Agent
risk: 免费端点按 OpenRouter 的 rate limit 文档限流，这一页没给数字，跑批量任务前先查文档和账号里的额度；欧盟区内路由暂不支持，欧盟节点访问要走区外；:free 版本由单一 provider 供货，该 provider 掉线就没有备份路由；模型刚发布，第三方评测还很少，重要任务建议先用小样本对比；训练数据来自 DeepSeek-V4-Flash-Base，长上下文里的行为未经验证。
source_url: https://openrouter.ai/prime-intellect/intellect-4:free
source: OpenRouter 模型页（2026-12-20 实读：「INTELLECT-4 is a 284B-parameter Mixture-of-Experts model (13B active) from Prime Intellect, post-trained from DeepSeek-V4-Flash-Base for long-running agentic work」「1M-token context with low, high, and max reasoning effort」「Price Free」「Released Dec 19, 2026」「This model is hosted by one provider」）
last_verified: '2026-12-20'
verified: true
draft: false
title_en: '[Global] INTELLECT-4 free on OpenRouter: 284B MoE with a 1M context'
value_en: free API access (INTELLECT-4, 284B MoE)
highlight_en: 'Prime Intellect''s INTELLECT-4 is free on OpenRouter as a :free model: a 284B-parameter mixture of experts with 13B active, a 1M-token context and low, high and max reasoning effort, built for long-running agentic work with tool calls from Python, context compaction and sub-agents. Released 19 December 2026.'
regions_en: '[Global] The page notes the model is "Not currently available through EU in-region routing"; no other regional limits are stated'
conditions_en: An OpenRouter account is enough to call the :free model and no card is needed; it is hosted by a single provider and OpenRouter does not route around it; the free endpoint is rate limited per OpenRouter''s rate-limit docs, whose numbers this page does not give, EU in-region routing is not available, and the model is days old.
risk_en: The free endpoint is rate limited under OpenRouter''s rate-limit docs, with no numbers on this page, so check them before batch work; EU in-region routing is not available; with one provider there is no fallback route if it goes down; the model is days old with little independent testing, so compare it on a small sample before relying on it; it is post-trained from DeepSeek-V4-Flash-Base and long-context behaviour is untested.
steps_en:
- Create an OpenRouter account and find prime-intellect/intellect-4:free
- Make an API key and set the model name to prime-intellect/intellect-4:free
- Raise reasoning effort to high or max when the task needs it
- For long jobs, let it call tools from a Python kernel and compact its own context
source_en: 'OpenRouter model page (read 20 December 2026: "INTELLECT-4 is a 284B-parameter Mixture-of-Experts model (13B active) from Prime Intellect, post-trained from DeepSeek-V4-Flash-Base for long-running agentic work", "1M-token context with low, high, and max reasoning effort", "Price Free", "Released Dec 19, 2026", "This model is hosted by one provider")'
body_en: 'Prime Intellect''s INTELLECT-4 is listed on OpenRouter as a free model. It is a 284B-parameter mixture of experts with 13B active, post-trained from DeepSeek-V4-Flash-Base for long-running agent work, and it behaves as a recursive language model: it acts by writing Python in a persistent kernel, calls tools from code, compacts its own context past the window and hands subtasks to sub-agents. It carries a 1M-token context with low, high and max reasoning effort, was released on 19 December 2026, and is hosted by a single provider.'
---
Prime Intellect 的 INTELLECT-4 在 OpenRouter 上以 :free 版本免费开放：284B 参数 MoE、13B 激活，从 DeepSeek-V4-Flash-Base 后训练而来，专为长跑 Agent 任务设计，能在常驻 Python kernel 里写代码调工具、自己压缩上下文、把子任务派给子 Agent。上下文 1M token，推理强度分 low / high / max 三档，2026-12-19 发布，目前只有一家 provider 供货。注册 OpenRouter 账号、不绑卡即可调用，免费档的速率限制以账号页为准。
