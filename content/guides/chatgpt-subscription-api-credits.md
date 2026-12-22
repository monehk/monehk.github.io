---
title: "ChatGPT Pro/Business：每月 $100–$500 额度"
url: chatgpt-subscription-api-credits
description: "ChatGPT Pro 三档每月送 $100/$200/$500 API 额度，Business 每工作区封顶 $500；要连续付费满 7 天才领得到，当月不用就作废。"
category: ai
date: 2026-12-06
verified: 2026-12-06
draft: false
read_note: "OpenAI 官方帮助页「API credits benefit for eligible ChatGPT subscriptions」（2026-12-06 实读）与 API 文档；金额、资格与有效期以该页为准，站内条目只做摘要。"
title_en: "ChatGPT Pro/Business: $100–$500 API Credit Monthly"
description_en: "ChatGPT Pro pays $100, $200 or $500 into a linked API org monthly, Business pools seats up to $500 a workspace, and credit expires if unused."
answer_en: "ChatGPT Pro 100, Pro 200 and Pro 500 pay $100, $200 and $500 of API credit into a linked API organization every month, and a Business workspace pools $20 per Standard seat and $100 per Premium seat up to $500. Plus, Free, Enterprise, Edu and legacy Codex seats get nothing, the paid subscription must have been active for seven days before the credit appears, and unused credit expires at the end of each cycle instead of rolling over. Checked 6 December 2026."
read_note_en: "OpenAI's official help page “API credits benefit for eligible ChatGPT subscriptions” (read 6 December 2026) and the API docs; the page governs amounts, eligibility and expiry, while the site entry is a summary."
body_en: |
  This isn't free credit but a benefit attached to a paid subscription: Pro 100/200/500 each month grants the same dollar amount to one linked API organization, while Business pools paid seats up to $500 a workspace. It doesn't raise ChatGPT or Codex limits and doesn't go into a personal usage-credit balance, so decide which organization to link and what happens to unused credit first.

  ## The short answer: the credit follows the subscription into one API organization

  - **Which plans qualify**: ChatGPT Pro 100, Pro 200 and Pro 500, plus Business workspaces with paid Standard or Premium seats. Plus, Free, free trials, Enterprise, Edu and legacy Codex seats don't qualify. See Step 1.
  - **How much**: The three Pro tiers grant $100 / $200 / $500 a month; Business adds $20 per Standard seat and $100 per Premium seat, pooled and capped at $500 a workspace. See Step 1.
  - **When you can claim**: The paid subscription must have been active for seven days. Changing Pro tiers can create a new subscription with the billing provider, restarting the wait. See Step 2.
  - **Does it renew**: Once linked, it is granted automatically each billing period; unused credit expires at the end of the cycle and does not roll over. See Step 4.

  ## Step one: check the subscription and seat qualify

  ### Only these plans qualify

  The official list is narrow: Pro 100/200/500 and Business workspaces with paid Standard or Premium seats. Business credit pools by seat: five Standard plus three Premium is $100 + $300 = $400; ten Standard plus four Premium would be $600 but the workspace cap makes it $500.

  - **Not eligible**: Plus, Free, free trials, Enterprise, Edu, legacy Codex seats and any account without a paid Pro or Business subscription.
  - **Seven-day wait**: Seven days from when the billing provider confirms the subscription started; changing tiers can restart the clock.
  - **One subscription, one organization**: One eligible subscription or workspace links to one API organization, and an organization can hold only one such active link.

  ## Step two: link the organization in ChatGPT or the API platform

  ### Two entry points, either works

  Either entry works; the keys are the same email and owning both the subscription and the API organization.

  1. ChatGPT route: sign in with the account holding Pro, open Settings → Billing for Pro or the workspace billing settings for Business, and start the API credits claim.
  2. API route: sign in to the API Platform with the subscription email, choose an organization you own, open Billing and pick the subscription or workspace.
  3. Check the receiving organization's name and ID: granted credit cannot move to another organization, and unlinking immediately loses unused promotional credit.
  4. After linking, check API Billing → Credit grants, then call with that organization's key.

  > [!NOTE]
  > **The first grant can be partial**: The first grant is prorated for the days left in the current cycle: a $100 tier activated halfway through gets about $50, with the full amount next cycle. Annual Business gets the year upfront, capped at $6,000.

  ## Step three: what the credit pays for, and what it doesn't

  ### What the credit offsets

  The credit covers paid API usage billed to the linked organization, including Responses, Chat Completions, Agents, Decisions, GPT-Live and Realtime. Promotional credit is used before purchased API balance. It doesn't raise ChatGPT or signed-in Codex limits and doesn't feed ChatGPT's personal usage-credit or Business workspace balance.

  - **ChatGPT and API bill separately**: The subscription is billed by ChatGPT and API usage by the organization; the credit only offsets the latter.
  - **Codex via API key**: OpenAI says this usage isn't covered; don't treat it as extra Codex capacity.
  - **Teammates need separate access**: A Business seat doesn't grant API organization or project access; invite teammates separately.

  ## Step four: unused credit expires with the cycle

  - **Monthly expiry**: Monthly grants expire at the end of the subscription billing cycle with no rollover; annual Business credit expires at the end of the annual cycle.
  - **The benefit can change**: OpenAI says the benefit may change or be removed, and automatic grants depend on it remaining available and the subscription staying eligible.
  - **Tier changes and cancellations**: Changing Pro tiers can create a new subscription and restart the seven days; after cancelling, grants stop and unused credit expires with the cycle.

  ## Step five: is upgrading to Pro for the credit worth it?

  The arithmetic is simple: Pro 100 costs $100 a month and grants $100 of API credit, the 200 tier is $200/$200 and the 500 tier $500/$500 — always 1:1. If you already spend that much on the API each month, using the full credit means the subscription covers your API bill. But unused credit expires with the cycle, can't be cashed out or moved to another organization, and doesn't raise ChatGPT or Codex limits.

  - **You already use the API**: If your monthly API spend reliably matches the subscription price, the matching tier effectively makes ChatGPT free — provided you use the full credit each month.
  - **Only for the credit**: If your API spend is below the subscription price, the difference is a net cost; don't upgrade because the credit looks like free money.
  - **Teams: look at seats**: Business pools paid seats up to $500 a workspace a month; work out the team's real API usage before adding seats.

  ## Step six: how it compares with Google AI Pro's AI Studio credit

  Both attach API credit to a subscription, but differently: OpenAI grants the subscription price in credit each month and it expires with the cycle; Google AI Pro grants $10 a month in Google Cloud credit ($40 on Ultra 5x, $100 on Ultra 20x), claimed in AI Studio and valid for 12 months per grant. Google's amount is smaller and lasts longer; OpenAI's ratio is higher but the credit must be used that month.

  - **Monthly credit**: OpenAI grants $100/$200/$500 on the three Pro tiers (Business pools to $500); Google grants $10, $40 on Ultra 5x and $100 on Ultra 20x.
  - **Validity**: OpenAI expires at the end of the billing cycle with no rollover; each Google grant lasts 12 months.
  - **How to claim**: OpenAI links one organization in ChatGPT Billing or the API Platform with the same email; Google is claimed in AI Studio and needs a developer profile.
  - **Which to pick**: If your monthly API spend already matches a Pro price, OpenAI's 1:1 credit is worth more; for small usage you want to keep for a year, Google's 12-month validity suits better. The rules are separate, so don't mix them.

  > [!NOTE]
  > **Google's rules live in the other guide**: The Google amounts, claim path and 12-month validity come from our other guide, written against Google's official pages; the two sets of rules are separate, so don't mix up their expiry.

  ## FAQ

  - **Does ChatGPT Plus qualify?**: No. The official list is Pro 100/200/500 and Business with paid Standard or Premium seats; Plus, Free and free trials are excluded.
  - **When do the seven days start?**: From when the billing provider confirms the subscription started; changing Pro tiers can create a new subscription and restart the seven days.
  - **Can credit be cashed out or moved?**: No. It only goes to the linked API organization, and unlinking immediately loses unused promotional credit.
  - **What if I don't use it all?**: It expires at the end of the cycle with no rollover; annual Business credit expires at the end of the annual cycle.
  - **Does it change Codex or ChatGPT limits?**: No. OpenAI says it doesn't raise ChatGPT or signed-in Codex limits, and Codex usage via API key isn't covered.
  - **Do teammates get API access?**: No. A Business seat doesn't grant API organization or project access; invite them separately.

  ## Related on this site

  - [ChatGPT Pro/Business API credits: up to $500 a month](/en/d/chatgpt-pro-business-api-credits/): The entry version with allowance, conditions and steps →
  - [Google AI plans and Cloud credit: Pro $10, Ultra $40/$100](/en/guides/google-ai-plan-api-credits/): The same subscription-benefit idea at Google Cloud →
---
这不是免费额度，而是付费订阅的附加权益：Pro 100/200/500 三档按月把等额美元打进一个绑定的 API 组织，Business 按付费席位合并、每工作区每月封顶 $500。它不提高 ChatGPT 或 Codex 的使用上限，也不进个人usage-credit 余额；用之前先把「绑哪个组织、当月不用会怎样」想清楚。

## 先说结论：钱跟着订阅走，只进一个 API 组织

- **哪些订阅有**：ChatGPT Pro 100、Pro 200、Pro 500，以及有付费 Standard / Premium 席位的 Business 工作区；Plus、Free、免费试用、Enterprise、Edu 与旧 Codex 席位都不算。见「第一步」。
- **每月多少**：Pro 三档每月分别 $100 / $200 / $500；Business 每席 Standard $20、Premium $100，按付费席位合并，每工作区每月封顶 $500。见「第一步」。
- **什么时候能领**：付费订阅须连续有效满 7 天才能领；换 Pro 档位可能被计费方当成新订阅，7 天重新计算。见「第二步」。
- **会不会自动续**：绑定成功后每个计费周期自动发，不用每月手动领；但当月没用完的额度在周期结束作废，不结转到下月。见「第四步」。

## 第一步：先确认订阅与席位算不算

### 官方只认这几档

官方把「有资格的计划」写得很窄：Pro 100/200/500，以及有付费 Standard 或 Premium 席位的 Business 工作区。Business 的额度按席位池化：5 个 Standard + 3 个 Premium = $100 + $300 = $400；10 个 Standard + 4 个 Premium 名义 $600，但工作区封顶 $500。

- **不算的计划**：Plus、Free、免费试用、Enterprise、Edu、旧 Codex 席位，以及任何不是 Pro/Business 付费订阅的账号。
- **7 天等待**：从订阅被计费方确认生效的时间起算满 7 天；中途换档可能重新起算。
- **一个订阅只绑一个组织**：一个符合条件的订阅/工作区只能绑一个 API 组织，一个 API 组织也只能有一个这样的有效绑定。

## 第二步：在 ChatGPT 或 API 后台绑定组织

### 两条入口，任选一条

两条入口都可以，关键是两边邮箱一致、你同时是订阅所有者和 API 组织所有者。

1. ChatGPT 路径：用持有 Pro 的账号登录，Pro 进 Settings → Billing，Business 进工作区账单设置，找到「API credits」权益并开始领取。
2. API 平台路径：用订阅邮箱登录 API Platform，选一个你拥有的组织，进 Billing 找到同一项权益，选订阅或工作区确认。
3. 确认接收额度的组织名称与 ID：额度一旦发出不能转到别的组织，解除绑定会立刻失去未用的促销额度。
4. 绑定后到 API Billing → Credit grants 确认额度到账，再用该组织的 Key 调用。

> [!NOTE]
> **第一次可能只发一部分**：首期按当前计费周期剩余天数折算：$100 的档位在周期过一半时首次激活，大约只到 $50；下个周期自动发全额。年付 Business 一次发全年、封顶 $6,000。

## 第三步：额度能付什么，不能付什么

### 抵的是什么账单

额度只作用于绑定的那个 API 组织的付费 API 用量，包括 Responses、Chat Completions、Agents、Decisions、GPT-Live、Realtime 等按量计费；促销额度会先用，再扣你买的 API 余额。它不提高 ChatGPT 或登录版 Codex 的使用上限，也不进 ChatGPT 的个人 usage-credit 或 Business 工作区额度。

- **ChatGPT 与 API 分开计费**：订阅费付给 ChatGPT，API 用量按组织账单结算；额度只抵后者。
- **Codex 用 API Key 的消耗**：官方说明这部分不适用该额度；别把它当成 Codex 的加量包。
- **团队成员要单独授权**：Business 席位不会自动给同事 API 组织或项目权限，需要单独邀请。

## 第四步：当月不用就作废，别囤

- **按月清零**：每月赠款在订阅计费周期结束时作废，未用部分不结转；年付 Business 的全年额度在年度周期结束时作废。
- **权益可能变**：官方写明该权益未来可能调整或取消，自动续发取决于权益仍然存在且订阅仍有资格。
- **换档/退订**：换 Pro 档位可能生成新订阅并重新计算 7 天；退订后不再续发，未用额度按周期结束作废。

## 第五步：为了这笔额度升级 Pro，值不值？

把账算直白：Pro 100 每月付 $100、送 $100 API 额度，200 档 $200/$200，500 档 $500/$500，比例都是 1:1。如果你本来每月就要花掉这么多 API 费用，额度用满等于 API 这部分由订阅买单；但额度当月不用就作废，不能提现、不能转到别的组织，也不会提高 ChatGPT 或 Codex 的使用上限。

- **本来就用 API**：每月 API 支出稳定达到订阅价，升到对应档位相当于「ChatGPT 免费用」，前提是每月都能把额度花完。
- **只为额度**：每月 API 用不到订阅价，差额就是净支出；不要为了「看起来送钱」升级。
- **团队看席位**：Business 按付费席位池化、每工作区每月封顶 $500；先算清团队真实 API 用量，再决定要不要加席。

## 第六步：和 Google AI Pro 的 AI Studio 额度比

两家都是「订阅附赠 API 额度」，但口径不同：OpenAI 是订阅价等额、按月发放、当周期作废；Google AI Pro 是每月 $10 Google Cloud 额度（Ultra 5x $40、Ultra 20x $100），需要在 AI Studio 自己领，单笔额度 12 个月内有效。Google 的金额小、有效期长；OpenAI 的比例高、但必须当月用掉。

- **每月额度**：OpenAI 是 Pro 三档 $100/$200/$500（Business 池化封顶 $500）；Google 是 $10，Ultra 5x $40、Ultra 20x $100。
- **有效期**：OpenAI 当月计费周期结束作废、不结转；Google 每笔 12 个月有效。
- **领取方式**：OpenAI 在 ChatGPT Billing 或 API Platform 绑定一个组织，两边邮箱一致；Google 在 AI Studio 里领，需先有开发者资料。
- **怎么选**：本来每月 API 支出就到 Pro 订阅价，OpenAI 的 1:1 额度更值；用量小、想留一年慢慢用，Google 的 12 个月有效期更合适。两边规则独立，别混算。

> [!NOTE]
> **Google 的规则看另一篇**：Google 这边的金额、领取与 12 个月有效期，来自本站另一篇按 Google 官方页写的指南；两边规则独立，别把有效期混在一起算。

## 常见问题

- **ChatGPT Plus 有吗？**：没有。官方只列 Pro 100/200/500 与有付费 Standard/Premium 席位的 Business；Plus、Free、免费试用都不算。
- **7 天从哪天算？**：从计费方确认订阅生效的时间算；中途换 Pro 档位可能生成新订阅，7 天重新计算。
- **额度能提现或转组织吗？**：不能。额度只进绑定的那个 API 组织，解除绑定会立刻失去未用的促销额度。
- **当月没用完怎么办？**：周期结束作废，不结转到下月；年付 Business 的全年额度也是年度周期结束作废。
- **会影响 Codex 或 ChatGPT 限额吗？**：不会。官方写明不提高 ChatGPT 或登录版 Codex 的使用上限，用 API Key 的 Codex 消耗也不适用。
- **团队成员自动有 API 权限吗？**：没有。Business 席位不给 API 组织或项目权限，要单独邀请。

## 站内相关

- [ChatGPT Pro/Business 订阅附赠 API 额度：每月最高 $500](/d/chatgpt-pro-business-api-credits/)：额度、门槛与步骤的条目版 →
- [Google AI 套餐附赠 Cloud 额度：Pro $10、Ultra $40/$100](/guides/google-ai-plan-api-credits/)：同样是订阅附赠，换成 Google Cloud →
