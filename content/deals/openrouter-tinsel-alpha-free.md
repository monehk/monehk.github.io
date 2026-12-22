---
title: '[全球]OpenRouter匿名模型Tinsel Alpha：$0、100万上下文'
url: openrouter-tinsel-alpha-free
category: ai
link: https://openrouter.ai/stealth/tinsel-alpha
domain: openrouter.ai
brand: OpenRouter
value: 免费调用（输入/输出 $0，100 万上下文）
value_num: 10
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: OpenRouter 12/4 上架的匿名模型 Tinsel Alpha：输入输出都 $0、100 万上下文，主打高频改代码与工具调用，随时可能下架
regions: '[全球]openrouter.ai，中国大陆IP被拒（第三方实测）'
kyc_level: none
start: '2026-12-04'
end: '2026-12-08'
conditions: 需 OpenRouter 账号与 API Key；匿名预览期免费，官方可随时结束或改价；数据可能被提供方留存（不用于训练），别放敏感代码。
steps:
- 在 openrouter.ai 选模型 stealth/tinsel-alpha
- 用现有 OpenRouter Key 调 /chat/completions
- 长任务交给大模型规划、它只跑单步
- 随时看模型页，标价变 Free 结束就不能用了
risk: 匿名模型随时结束、随时改价；提示词与补全会被提供方留存；第三方实测中国大陆 IP 请求被拒；吞吐低、延迟约 12 秒，不适合当主力。
source: OpenRouter Tinsel Alpha 模型页 2026-12-06 实读（stealth/tinsel-alpha、Price Free、Context 1.0M、Released Dec 4 2026、offered free to use to gather feedback、提示词与补全 may be retained by the provider but are not used for training、吞吐 15 tok/s、延迟 12.15 s）+ 2026-12-10 复核：models 接口 474 条里已无 stealth/tinsel-alpha，模型页顶部写明「This stealth model was developed and operated by Meta, revealed to be Muse Ember 1.1」
last_verified: '2026-12-10'
verified: true
draft: false
title_en: '[Global] Tinsel Alpha on OpenRouter: $0, 1M context'
value_en: Free calls ($0 in and out, 1M context)
highlight_en: 'OpenRouter listed the stealth model Tinsel Alpha on Dec 4: free input and output, 1M context, built for high-volume code edits and tool calls, and it can vanish any time'
regions_en: '[Global] openrouter.ai; mainland China IPs rejected (third-party tests)'
conditions_en: An OpenRouter account and API key are needed; it is free during the stealth preview and can end or be repriced at any time; data may be retained by the provider, so keep sensitive code away.
risk_en: A stealth model can disappear or change price without notice; prompts and completions are retained; mainland China IPs were rejected in third-party tests; throughput is low at around 12 seconds of latency, so it is no daily driver.
body_en: 'Tinsel Alpha (model ID stealth/tinsel-alpha) is a stealth model on OpenRouter pitched as a small model for high-volume coding and tool use: the price is Free, input and output are both $0, the context is 1.0M and it was released on 4 December 2026. OpenRouter says it is offered free to gather feedback, that prompts and completions may be retained by the provider but are not used for training, and the Stealth Model Terms cover the rest. Measured throughput is about 15 tok/s at roughly 12 seconds of latency, so it suits single steps rather than heavy lifting. It was retired on 8 December 2026: stealth/tinsel-alpha is gone from OpenRouter''s models API, and the page now says it was developed and operated by Meta and revealed to be Muse Ember 1.1, which OpenRouter itself calls an early version; to keep using that model, the Muse Ember 1.1 free API entry on this site covers meta/muse-ember-1.1:free, free until 15 December 2026.'
steps_en:
- Pick the model stealth/tinsel-alpha on openrouter.ai
- Call /chat/completions with your existing OpenRouter key
- Let a larger model plan the work and use this one for single steps
- Recheck the model page; when the price stops being Free it is over
source_en: OpenRouter Tinsel Alpha model page read 2026-12-06 (stealth/tinsel-alpha, price Free, context 1.0M, released Dec 4 2026, offered free to gather feedback, prompts and completions may be retained but not used for training, 15 tok/s, 12.15 s latency)
---
Tinsel Alpha（模型 ID stealth/tinsel-alpha）是 OpenRouter 上的 stealth 模型，官方定位小模型、跑高频编码与工具调用：价格栏 Free、输入输出都 $0、上下文 1.0M，2026-12-04 上架。官方写明是为收集反馈而免费提供，提示词与补全可能被提供方留存但不用于训练，其余走 Stealth Model Terms。实测吞吐约 15 tok/s、延迟约 12 秒，适合当执行步骤的小模型，不适合当主力。

这条 2026-12-08 已经下线：OpenRouter 的模型接口里没有 stealth/tinsel-alpha 了，模型页现在写明它由 Meta 开发、揭晓为 Muse Ember 1.1，OpenRouter 自己的说法是 Tinsel Alpha 属 Muse Ember 1.1 的早期版本。想接着用这个模型，站内另有一条 Muse Ember 1.1 免费 API，走 OpenRouter 的 meta/muse-ember-1.1:free，免到 2026-12-15。
