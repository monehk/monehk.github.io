---
title: '[中国区]七牛云Conatus融合模型：实名后每天免费1亿Token（至2026-12-31）'
url: qiniu-conatus-free-100m-daily
category: ai
link: https://www.qiniu.com/ai/free-models/conatus-2026
domain: qiniu.com
brand: 七牛云
value: 1 亿 Token/日（充 ¥100 升 10 亿）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 1024 程序员节限时活动：实名认证后每天 1 亿 Token，OpenAI SDK / Claude Code / Codex 直接接，额度用完不扣钱
regions: '[中国区] 七牛云账号并完成实名认证；未认证不发放额度也无法调用'
kyc_level: cn_ok
start: '2026-10-24'
end: '2026-12-31'
conditions: 需登录并完成实名认证；单笔>100元且已到账的充值才升到10亿/日（历史充值同样计入，多笔不累计）；受风控限制的账号不可调用；活动2026-12-31 23:59结束，结束后即使还有剩余额度也停止调用。
steps:
- 登录七牛云控制台完成实名认证
- 在模型页创建 API Key（同账号所有 Key 共享额度）
- 把 BaseURL 设为 https://api.qnaigc.com/v1，模型填 qiniu/conatus-free，按 OpenAI 或 Messages 协议调用
risk: 12-31 活动结束即停服、不转付费；额度用尽直接拒绝；官方建议不要用于敏感数据或生产环境；实名信息的用途由平台条款决定。
source_url: https://www.qiniu.com/ai/free-models/conatus-2026
source: 七牛云 Conatus Free 官方活动页（2026-11-20 核验）+ 访客投稿邮件（2026-11-19 21:08，原帖 X 链接已删，改指官方活动页）；七牛Conatus官方活动页（2026-11-24复核：活动至11/30 23:59北京时间，已认证每日1亿Token、充值>100元提至10亿）；2026-12-12 复核：官方活动页仍标「活动进行中」，日期 2026-10-24 00:00 至 12-31 23:59（北京时间），已认证 1 亿/日、认证后单笔>100 元到账充值 10 亿/日、额度用尽直接报错均未变
last_verified: '2026-12-12'
verified: true
draft: false
title_en: '[CN] Qiniu Conatus free model: 100M tokens a day after real-name verification (until Dec 31)'
value_en: 100M tokens/day (10B after a ¥100 top-up)
highlight_en: 'A 1024 Programmer''s Day promo: 100M tokens every day once you pass real-name verification, callable from the OpenAI SDK, Claude Code or Codex; when the quota runs out nothing is charged.'
regions_en: '[CN] A Qiniu account with real-name verification; unverified accounts get no quota and cannot call'
conditions_en: Sign in and pass real-name verification; only a single cleared top-up above ¥100 raises the limit to a billion a day, past top-ups counting but multiples not adding; risk-flagged accounts cannot call; the campaign ends at 23:59 on 31 December 2026, after which calls stop even with quota left.
risk_en: Service stops when the event ends on Dec 31 and does not move to paid; an exhausted quota is rejected; Qiniu advises against sensitive data or production use; the platform's terms govern what it does with your verification details.
body_en: 'Qiniu''s limited-time free model Conatus from its 24 October programmers'' day: the campaign runs from 00:00 on 24 October to 23:59 on 31 December 2026 Beijing time under model ID qiniu/conatus-free, a single fused identifier fronting several top models. Verified users get 100 million tokens a day, rising to a billion a day after any single top-up above ¥100 that has cleared, with multiple top-ups not accumulating and packs or subscriptions not counting. Tokens count input plus output, cached input included, shared across an account''s API keys and reset at 00:00 without rollover. There is no pay-as-you-go this round: running out returns an error rather than billing a balance, pack, subscription or points, and never switches to a paid model. The BaseURL is https://api.qnaigc.com/v1 with Completions and Messages protocols for the OpenAI SDK, Codex and Claude Code, a 1M context and 128K of output.'
steps_en:
- Sign in to the Qiniu console and complete real-name verification
- Create an API key on the models page (every key on the account shares the quota)
- Point the base URL at https://api.qnaigc.com/v1, set the model to qiniu/conatus-free and call it over the OpenAI or Messages protocol
source_en: 'Qiniu Conatus Free official event page (checked 2026-11-20) + visitor submission email (2026-11-19 21:08, linking an X post); rechecked 2026-12-01: the official page now runs the campaign from 00:00 on 24 October to 23:59 on 31 December 2026 Beijing time with the same quotas (100M a day verified, 1B after a single top-up above ¥100)'
brand_en: Qiniu Cloud
---
七牛云在1024程序员节推出的限时免费模型Conatus：活动2026-10-24 00:00至12-31 23:59（北京时间），模型ID qiniu/conatus-free，对外只暴露这一个「融合」标识，背后聚合多个顶级模型。已实名认证的用户每天1亿Token；任意一笔大于100元且已到账的充值后提升到每天10亿（多笔不累计，买资源包或订阅不算充值）。额度按输入+输出计，命中缓存的输入也计入，同账号所有API Key共享，每日00:00重置不结转。本期只有免费额度、没有按量付费：额度用尽直接报错，不扣余额、资源包、订阅额度或积分。BaseURL https://api.qnaigc.com/v1，兼容Completions与Messages协议，可接OpenAI SDK、Codex、Claude Code；1M上下文、128K最大输出。
