---
title: '[全球]HPC-AI Model APIs：注册送$2（邀请码HPCAI-MAPI拿$4，OpenAI兼容）'
url: hpc-ai-model-apis-2-credit
category: ai
link: https://www.hpc-ai.com/model-apis
domain: hpc-ai.com
brand: HPC-AI
value: $4（含邀请码）
value_num: 4
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Kimi K2.5、MiniMax M2.5 等 20+ 模型走 OpenAI 兼容接口，首充前 5 请求/分钟也能跑 agent
regions: '[全球] 除中国大陆（官方条款明确不向Mainland China用户提供）'
kyc_level: none
start: ''
end: ''
conditions: 需注册并创建API Key；$2每账号一次性、邀请码总额度$4；官方写「赠额有限」用完为止；未公布额度有效期；不向中国大陆提供；Claude Opus 4.6在L0有更高tokens/分钟，DeepSeek V4 Pro的L0 RPM为0。
steps:
- 到 hpc-ai.com/models-console 注册（注册时填邀请码 HPCAI-MAPI）
- 在 API Key 页创建密钥，导出 HPC_AI_API_KEY
- BaseURL 填 https://api.hpc-ai.com/inference/v1，模型填 moonshotai/kimi-k2.7-code 等可调用 ID
risk: 明确不服务中国大陆；赠额有限、用尽即止；免费层速率低（5 RPM），不适合批量任务。
source_url: https://www.hpc-ai.com/blog/Introducing-Model-API
source: HPC-AI 官方博客 Introducing Model APIs + Quickstart 与 Rate Limit 文档（2026-11-20 核验）+ awesome-free-ai-coding 探针记录（2026-11-19）+ 访客投稿邮件（2026-11-19 19:49）
last_verified: '2026-11-20'
verified: true
draft: false
title_en: '[Global] HPC-AI Model APIs: $2 on signup, $4 with invite code HPCAI-MAPI, OpenAI-compatible'
value_en: $4 including the invite code
highlight_en: 20+ open models such as Kimi K2.5 and MiniMax M2.5 behind one OpenAI-compatible endpoint, usable for agents at 5 requests a minute before the first deposit.
regions_en: '[Global] Everywhere except mainland China, which the terms explicitly exclude'
conditions_en: Register and create an API key; $2 once per account, $4 total with the code; the official notice says credit is limited while it lasts; validity is unpublished; mainland China is excluded; Claude Opus 4.6 gets more tokens a minute at L0 and DeepSeek V4 Pro has 0 RPM at L0.
risk_en: Mainland China is excluded. Credit is limited and stops when used up, and the free tier's 5 requests a minute will not carry batch work.
body_en: Launch gave every user $2 and registering with code HPCAI-MAPI totals $4 rather than adding to it; the OpenAI-compatible Model APIs switch more than 20 popular open models on one key, including Kimi K2.5 and MiniMax M2.5. At MiniMax 2.5 pricing $2 is roughly 4.3M input and 1.07M output tokens. Point the BaseURL at https://api.hpc-ai.com/inference/v1 and use the OpenAI SDK or the Codex CLI. Before any top-up the account is L0 at five requests a minute per account and model, with a 2M tokens a minute ceiling on standard models, and spending alone does not reach L1.
steps_en:
- Register at hpc-ai.com/models-console (enter the invite code HPCAI-MAPI during signup)
- Create a key on the API key page and export HPC_AI_API_KEY
- Set the base URL to https://api.hpc-ai.com/inference/v1 and use a callable model ID such as moonshotai/kimi-k2.7-code
source_en: HPC-AI official 'Introducing Model APIs' blog plus Quickstart and Rate Limit docs (checked 2026-11-20) + awesome-free-ai-coding probe record (2026-11-19) + visitor submission email (2026-11-19 19:49)
---
官方发布时给所有用户$2免费额度，用邀请码HPCAI-MAPI注册总额度$4（是总额度，不是叠加）；接口是OpenAI兼容的Model APIs，一套key可切20余款热门开源模型（Kimi K2.5、MiniMax M2.5等）。按MiniMax 2.5价格折算，$2约等于430万输入+107万输出token。BaseURL https://api.hpc-ai.com/inference/v1，OpenAI SDK/Codex CLI都能配。首充前为L0：5请求/分钟/账号/模型，标准模型另有200万tokens/分钟上限；消费本身不会升到L1。
