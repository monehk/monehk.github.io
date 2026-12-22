---
title: '[全球]Tabstack（Mozilla）：新账号10,000credits免费、免绑卡'
url: tabstack-free-10k-credits
category: ai
link: https://tabstack.ai/pricing
domain: tabstack.ai
brand: Tabstack
value: 10,000 credits（≈ 1,000 次网页转 Markdown 或 40 次 Fast Research）
value_num: 3
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Mozilla 做的 agent 联网 API：新账号直接给 10,000 credits、不要卡，够跑 1,000 次网页转 Markdown 或 40 次带引用的 Fast Research；试用额度用完就停，不会转成账单
regions: '[全球] 注册即得，无需信用卡'
kyc_level: none
start: ''
end: ''
conditions: 注册账号即可、免绑卡；10,000 credits是一次性试用额度，用完即止、不按周期刷新；Balanced研究模式需Team及以上，试用只能用Fast；单账号限流15次/分钟。
steps:
- 在 tabstack.ai 注册账号（无卡）
- 控制台创建 API Key，确认余额显示 10,000 credits
- '调用 /extract（Markdown 或 JSON）或 /research（mode: fast）'
- 在控制台看每个动作扣了多少 credits，用完即止
risk: 10,000 credits 按官方超额价折算只值约 $3，是试用不是长期免费；Research 一次可能跑多轮、按动作计费，跑之前先用控制台的单次估算；试用没有超额保护之外的兜底，别接生产。
source_url: https://www.producthunt.com/products/tabstack
source: Tabstack 官方定价页与文档 FAQ（2026-11-20 核对）+ Product Hunt 2026-11-19 首发页
last_verified: '2026-11-20'
verified: true
draft: false
title_en: '[Global] Tabstack by Mozilla: 10,000 free credits for new accounts, no card'
value_en: 10,000 credits (about 1,000 Markdown extractions or 40 fast research runs)
highlight_en: Mozilla's web API for agents gives every new account 10,000 credits with no card, enough for 1,000 page-to-Markdown extractions or 40 cited fast research runs. The trial stops when the credits run out.
regions_en: '[Global] Sign up and get it with no credit card'
conditions_en: An account with no card; the 10,000 credits are one-time and do not refresh; Balanced research needs Team or above, leaving Fast for trials; one account is limited to 15 requests a minute.
risk_en: At the published overage rate the 10,000 credits are worth only about $3, so this is a trial rather than a lasting free tier. Research can chain several actions and bills each one, so use the console estimate before running it. Do not point production at a trial account.
body_en: 'Mozilla''s web API for agents: the pricing page gives every new account 10,000 free credits without a card. Actions cost credits: Extract to Markdown 10, Extract to structured JSON 50, Generate 100, Automate browser actions 100, Research Fast 250 and Research Balanced 350, so 10,000 is about 1,000 Markdown extracts or 40 Fast Research runs. Search, page reading, gap checking, synthesis and citations all happen outside the model, returning a cited Markdown report, and Mozilla says it never trains on your data and is private by default. Trial accounts cannot overspend: requests stop when credits run out. Paid plans are Starter at $10 a month (100,000 credits), Team $99 and Pro $499.'
steps_en:
- Register at tabstack.ai with no card
- Create an API key in the console and confirm the balance shows 10,000 credits
- 'Call /extract (Markdown or JSON) or /research with mode: fast'
- Check in the console how many credits each action spent; requests stop when they are gone
source_en: Tabstack official pricing page and docs FAQ (checked 2026-11-20) + Product Hunt launch 2026-11-19
---
Mozilla做的agent联网API，官方定价页写明每个新账号自带10,000免费credits、无需信用卡。额度按动作消耗：Extract网页转Markdown 10、Extract结构化JSON 50、Generate 100、Automate（浏览器操作）100、Research Fast 250、Research Balanced 350；即约1,000次Markdown抽取或40次Fast Research。平台把搜索、读页、缺口检查、综合与引用都在模型外部完成，返回带引用的Markdown报告；官方称从不用于训练、默认私有。试用账号没有超额计费，credits用完请求就停；付费Starter $10/月（10万credits）、Team $99/月、Pro $499/月。
