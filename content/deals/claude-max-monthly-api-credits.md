---
title: '[全球]Claude Max/Ultra订阅每月送API额度：Max$100、Ultra$200，Team每席$20–$100（池上限$500/月）'
url: claude-max-monthly-api-credits
category: ai
link: https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans
domain: claude.com
brand: Anthropic Claude
value: $100–$200/月 API 额度（Team 池上限 $500/月）
value_num: 100
cost: 需要充值
value_tier: high
utility: false
backlogged: false
highlight: Anthropic 官方把 API 额度做进订阅里：Max（$100/月）每月送 $100、Ultra（$200/月）每月 $200，Team 按 Standard 席 $20、Premium 席 $100 合并成一个池、上限 $500/月；在 claude.ai 里把 Claude Console 组织关联过去就能拿去写应用，不用另外绑卡
regions: '[全球] 有Max/Ultra/Team有效订阅即可，额度每计费周期刷新；免费版、Pro、Enterprise不在范围'
kyc_level: none
identity_requirement: email
funding_requirement: paid_plan
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 订阅须有效、状态正常且在该档位满7天；须在claude.ai的Settings›Billing（Team为组织账单）关联Console组织，领取者须为Owner/Admin/Billing角色；一组织只能接一个订阅、一订阅只能接一个组织；额度每周期刷新、不结转；只覆盖Claude API/Playground/Managed Agents/Agent SDK，不含交互式Claude Code与订阅额外用量；领取与使用都无需在Claude Platform绑卡。
steps:
- 确认自己订阅的是 Max / Ultra（或 Team 的 Owner），且已满 7 天
- 在 platform.claude.com 建一个 Claude Console 组织（已有就用现成的），确保登录邮箱与 claude.ai 一致
- 回 claude.ai → Settings › Billing → API credits → Link organization，选中该组织并确认
- 到 Console 的 Billing 页核对额度金额与到期日
- 用该组织的 API key 调用 Claude API；额度用完后按自有余额或 auto-reload 继续
risk: '本质是订阅附赠，先要付 $100/月起的订阅费；额度不是现金、过周期清零，不含 Claude Code 终端与 IDE 用量；只能绑一个 Console 组织；分批推送，刚满 7 天可能没入口。'
source_url: https://claude.com/pricing
source: Anthropic 官方帮助中心《Monthly API credits for Max, Ultra, and Team plans》（2026-11-22 读取：档位金额、7 天门槛、关联流程、覆盖范围）+ claude.com/pricing（Max $100 / Ultra $200、注明每月附赠 API 额度）+ linux.do 社区实测帖（2026-10-08 领取与到账反馈）
last_verified: '2026-11-22'
verified: true
draft: false
title_en: '[Global] Claude Max/Ultra: $100–$200 API credits/mo'
value_en: $100–$200/mo API credits
highlight_en: 'Anthropic folded API credits into its subscriptions: Max ($100/mo) grants $100 of Claude API credit a month, Ultra ($200/mo) grants $200, and Team grants $20 per Standard seat and $100 per Premium seat pooled into one balance capped at $500 a month. Link a Claude Console organization from claude.ai and build with it without adding a card.'
regions_en: '[Global] An active Max, Ultra or Team plan is enough; credits refresh each billing cycle; Free, Pro and Enterprise excluded'
conditions_en: An active plan in good standing for seven days at the eligible tier; link the Console organization from claude.ai Settings > Billing (organization billing for Team), as the claimer needs the Owner, Admin or Billing role; one organization per plan and one plan per organization; credits refresh each cycle without rollover; coverage is the Claude API, Playground, Managed Agents and Agent SDK but not interactive Claude Code or plan extra usage; no card is needed on the Claude Platform.
risk_en: 'This rides on a paid subscription from $100 a month, so it is not free money; the credit is not cash, resets each cycle, and does not cover Claude Code terminal or IDE usage; only one Console organisation can be linked, changing it needs support; the rollout is gradual.'
body_en: Since 7 October 2026 Max ($100 a month) includes $100 of Claude API credit a month and Ultra ($200) includes $200; Team pools per seat (Standard $20, Premium $100) into one pot capped at $500 per organization a month, with discounted nonprofit and research Team plans on the same terms. Free, Pro and Enterprise are out. In claude.ai open Settings > Billing (organization billing for Team), choose API credits then Link organization and link a Claude Console organization; one plan per organization and one organization per plan, with support needed to change a wrong link. The credit covers the Claude API (Messages and Batches), Playground, Managed Agents and the Agent SDK, including claude -p run with the organization's key, but not interactive Claude Code, plan extra usage or Claude on Bedrock, Vertex AI or Microsoft Foundry; it refreshes each cycle without rollover, is shared by the organization's API keys and is spent before purchased credit. Community tests (linux.do, 8 October 2026) confirm Max 5x claims $100, Max 20x $200 and a Team owner can claim, while some app-store subscribers never see the card.
steps_en:
- Confirm you are on Max or Ultra (or are a Team owner) and have been for seven days
- Create a Claude Console organization at platform.claude.com, or reuse one, signing in with the same email as claude.ai
- Back on claude.ai, open Settings > Billing > API credits > Link organization and confirm
- Check the amount and expiry on the Console billing page
- Call the Claude API with that organization's key; after the credit runs out it continues from your own balance or auto-reload
source_en: 'Anthropic Help Center ''Monthly API credits for Max, Ultra, and Team plans'' (read 22 November 2026: amounts, seven-day rule, linking flow, coverage) + claude.com/pricing (Max $100, Ultra $200, monthly API credit noted) + linux.do community reports (8 October 2026)'
brand_en: Anthropic Claude
---
2026-10-07起，Max（$100/月）每月送$100 Claude API额度，Ultra（$200/月）送$200；Team按席位（Standard $20、Premium $100）合并成一个池、每组织每月上限$500，折扣价的非营利与科研Team同口径。免费版、Pro、Enterprise不参与。在claude.ai的Settings›Billing（Team为组织账单）点API credits→Link organization，绑一个Claude Console组织即到账；一订一组织、不可混绑，绑错找客服。额度覆盖Claude API（Messages/Batches）、Playground、Managed Agents与Agent SDK（含组织API key跑的claude -p），不含交互式Claude Code、订阅额外用量及Bedrock/Vertex AI/Microsoft Foundry上的Claude；每周期刷新不结转，组织内API key共享，先花赠送额度再花自购额度。社区实测（linux.do 2026-10-08）Max 5x领$100、20x领$200、Team主号可领，部分商店内购用户领取卡片不显示。
