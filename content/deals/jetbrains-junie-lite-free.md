---
title: '[全球]JetBrains Junie Lite：免费AI编码智能体，每个JetBrains账号都有（免绑卡）'
url: jetbrains-junie-lite-free
category: ai
link: https://junie.jetbrains.com/docs/junie-lite.html
domain: jetbrains.com
brand: JetBrains
value: 免费、近乎不限量（$0）
value_num: 20
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: 不是试用、没有倒计时：免费 JetBrains 账号也能在 Air 与 Junie CLI 里用，首次请求自动开通，连卡都不用绑
regions: '[全球] 任意JetBrains账号（免费账号、AI Pro、AI Ultimate），在Air与Junie CLI中可用'
kyc_level: none
start: ''
end: ''
conditions: 仅在JetBrains Air与Junie CLI可用，不支持JetBrains AI Assistant；需JetBrains账号，不用AI订阅；配额未公布；发布帖脚注提过「至2026-12-31」，官方文档称长期免费档，二者不一致（待核实）。
steps:
- 装 JetBrains IDE（含 Air）或 Junie CLI，用 JetBrains 账号登录
- Air 里 Settings → AI | Air | Accounts 选「Junie Lite Only」；CLI 里输入 /model 选 Junie Lite
- 把改字段名、补测试骨架、更新 changelog 这类杂活交给它，难题再切回付费前沿模型
risk: 底层模型随时会换，配额不公布、触顶即停；只覆盖 JetBrains 自家工具链，换编辑器就用不了。
source_url: https://junie.jetbrains.com/blog/junie-lite/
source: JetBrains Junie Lite 官方文档与发布博客（2026-11-20 核验）+ JetBrains Air 授权说明（2026-11-11 更新）+ tahoo.tech 复核（2026-11-13）
last_verified: '2026-11-20'
verified: true
draft: false
title_en: '[Global] JetBrains Junie Lite: a free AI coding agent'
meta_desc_en: 'Not a trial and no countdown: any free JetBrains account gets Junie Lite in JetBrains Air and the CLI, live on the first request, with no card.'
value_en: Free, virtually unlimited ($0)
highlight_en: 'Not a trial and no countdown: a free JetBrains account gets it in Air and the Junie CLI, activated on the first request with no card at all.'
regions_en: '[Global] Any JetBrains account (free, AI Pro or AI Ultimate) in Air and the Junie CLI'
conditions_en: Only in JetBrains Air and the Junie CLI, not JetBrains AI Assistant; a JetBrains account without an AI subscription; no quota published; the launch post's footnote mentioned an end date of 31 December 2026 while the documentation calls it a long-term free tier — the two disagree, so treat the end date as unconfirmed.
risk_en: The underlying model can change, the quota is unpublished and requests stop at the ceiling, and it covers JetBrains tooling only.
body_en: 'Included with every JetBrains account, not a trial and with no countdown: the first request activates it automatically with no extra signup and no card. It works in JetBrains Air inside the IDE and in the Junie CLI, where /model selects it manually and otherwise Junie routes by task. The documentation says the underlying model is currently OpenAI GPT-6 Luna (the launch post said Qwen 3.6 27B) and JetBrains may swap it, so do not hardwire workflows to a model name. Usage is described as nearly unlimited with no published quota: at capacity requests simply stop rather than falling back. Inference runs on JetBrains'' own infrastructure, and prompts, code and output never reach model vendors or train anything.'
steps_en:
- Install a JetBrains IDE with Air, or the Junie CLI, and sign in with your JetBrains account
- In Air go to Settings → AI | Air | Accounts and pick 'Junie Lite Only'; in the CLI run /model and choose Junie Lite
- Hand it the mechanical work — renames, test scaffolds, changelogs — and keep frontier models for the hard parts
source_en: JetBrains official Junie Lite docs and launch post (checked 2026-11-20) + JetBrains Air authorization help (updated 2026-11-11) + tahoo.tech recheck (2026-11-13)
---
随每个JetBrains账号提供，不是试用、没有倒计时，第一次请求即自动开通，不用额外注册也不用绑卡；可在IDE里的JetBrains Air与Junie CLI使用，CLI输入/model可手动选，否则按任务自动路由。官方文档写底层模型当前是OpenAI GPT-6 Luna（发布帖写Qwen 3.6 27B），JetBrains会随时更换。用量「近乎不限量」但未公布配额：触到容量上限请求直接停止，不降级。推理只在JetBrains自有基础设施上跑，提示词、代码与输出不交给模型供应商、也不用于训练。
