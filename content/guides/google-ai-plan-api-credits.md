---
title: "Google AI 订阅的 API 额度：每月 $10–$100"
url: google-ai-plan-api-credits
description: "Google AI Pro 每月 $10、Ultra 每月 $40/$100 的 Cloud 额度不会自动到账：先建开发者资料、预充 $5 才能用，之前的月份不补发。"
category: ai
date: 2026-12-05
verified: 2026-12-05
draft: false
read_note: "Google 开发者计划、AI Studio、Gemini API、Google One 与 Google Cloud 官方页面，2026-12-05 读取；未写明的标待核实。"
title_en: "Google AI plan API credits: $10 to $100 a month"
description_en: "Google AI Pro includes $10 of Gemini API credit a month, Ultra $40 or $100 — but you must create a developer profile and prepay $5 first."
answer_en: "Google AI Pro carries $10 a month in Google Cloud credits, Ultra 5x $40 and Ultra 20x $100, each valid for 12 months, and AI Plus gets none. You have to claim it and create a developer profile first: months before that profile are not paid out, the Gemini API requires a $5 prepay, and the credit stops applying once that prepaid balance hits zero. Checked 5 December 2026."
read_note_en: "Google's official Developer Program, AI Studio, Gemini API, Google One and Google Cloud pages, read 5 Dec 2026; anything not stated is marked unverified."
body_en: |
  Most people sign up for Google AI Pro or Ultra for the Gemini app and the storage, and miss one line in the plan table: Google Developer Program premium benefits, a Google Cloud credit every month that can pay for metered usage such as the Gemini API. It doesn't land on its own: you create a developer profile and link a billing account to claim it.

  ## The short answer: you claim it, and prepay first

  - **What you get**: Google AI Pro gets $10 a month in Google Cloud credits, Ultra 5x $40 and Ultra 20x $100; AI Plus gets none. Each grant is valid for 12 months. See Step 1.
  - **Who it suits**: People already paying for Pro or Ultra who want the Gemini API for scripts, coding tools or small apps; subscribing just for the credit doesn't add up, since it's about half the monthly price. See Step 3.
  - **The big catch**: Months before you create a developer profile aren't paid out; on the Gemini API you must prepay at least $5 first, and the credit stops applying when that prepaid balance hits zero. See Steps 2 and 4.

  ## Step 1: how much each plan gets

  Amounts from the Developer Program benefits FAQ and the Google One plan table; prices are US prices.

  Credits are granted in US dollars and converted to the billing account's currency when claimed; prices in other countries are on the local plan page.

  - **Google AI Plus**: Monthly Cloud credit: None; US price: $4.99 a month; Notes: Google says Plus includes no Developer Program credits
  - **[Google AI Pro](/en/d/google-ai-studio-monthly-credits/)**: Monthly Cloud credit: $10; US price: $19.99 a month; Notes: $199.99 a year on the Google One plan page
  - **[Google AI Ultra 5x](/en/d/google-ai-studio-monthly-credits/)**: Monthly Cloud credit: $40; US price: $99.99 a month; Notes: Ultra is billed monthly only
  - **[Google AI Ultra 20x](/en/d/google-ai-studio-monthly-credits/)**: Monthly Cloud credit: $100; US price: $199.99 a month; Notes: Upgrading the plan raises the monthly grant

  The Developer Program itself costs nothing, and its standalone paid Premium and Enterprise subscriptions are closed. Google AI Pro, Ultra 5x and Ultra 20x are now the only way to get premium benefits. If you still hold a legacy standalone Premium subscription, Google says you must cancel it to use the credits that come with a Google One plan.

  ## Step 2: claim it inside AI Studio

  Since 13 Nov 2026 the claim flow lives inside Google AI Studio; these are the points to watch.

  1. Sign in to Google AI Studio with the personal @gmail.com account that holds the Pro or Ultra plan. It must be the primary subscriber; family members get an error.
  2. Open the claim-credits entry in the left menu; if you have no developer profile yet, the same dialog creates one.
  3. Pick a Cloud project and API key, or keep the default one created for you, then set up billing to link or create a Cloud Billing account; Prepay accounts must buy at least $5 of credit first.
  4. Accept the Developer Program terms and redeem, and leave the option to auto-apply future credits to this billing account checked, so later months need no manual claim.
  5. Use the paid API key in AI Studio or your own code; balance, expiry dates and usage are on AI Studio's Billing page.
  6. Before handing the key to a coding agent or long batch jobs, set a monthly spend cap for the project on the Spend page.

  > [!NOTE]
  > **You can also claim outside AI Studio**: The Developer Program benefits page at me.developers.google.com/benefits also lets you pick a billing account; ticking Always use this billing account applies every month automatically. If it shows a promo code instead, paste it on the Cloud console's Billing redeem page. If your billing account isn't in the list, you lack the billing.accounts.redeemPromotion role and need the billing admin to grant it.

  ## Step 3: what it can and can't pay for

  It's a Google Cloud promotional credit, not extra usage in the Gemini app.

  - **Pays for**: The benefits FAQ says it applies to Google Cloud and Google Maps Platform products, naming the Gemini API, Google AI Studio, Firebase, Gemini Enterprise Agent Platform and the Maps API; in AI Studio you can switch to the paid key once your subscription quota runs out.
  - **Standard exclusions**: Google Cloud's standard Discount Exclusions for promotional credits apply, such as committed use discounts, Spot VMs, Marketplace, third-party licences and support fees.
  - **No extra Gemini app or Antigravity quota**: Google One AI credits are a separate consumer system, and the AI Studio docs say they don't overlap; the plan's daily quota only applies inside the AI Studio web app, while the Cloud credit only covers requests made with a paid API key.
  - **No stacking, no moving**: Credits from several subscription accounts can't be combined on one billing account, and credits already applied to a billing account can't be moved to another.
  - **Not the $300 welcome credit**: Google Cloud's $300 welcome credit can't pay for the Gemini API or AI Studio on billing accounts opened after 2 Mar 2026; the Developer Program credit from your plan can.

  ## Step 4: expiry, no backdating and the $5 prepay

  - **12 months per grant**: Each monthly grant is valid for 12 months from issue, grants stack month to month and the earliest-expiring is spent first; whatever is left after a year expires and can't roll over further.
  - **Not retroactive**: Grants start only once you have a developer profile, whatever date your subscription began; months in between are lost.
  - **Issued on your claim anniversary**: New grants arrive on the monthly anniversary of the day you first claimed the benefit in the Developer Program, not the start of the month or your Google One billing date.
  - **Prepay $5 first**: On a Prepay billing account the Gemini API only draws promotional credits when there's some of your own balance in it; credits are spent before the prepaid money. If the prepaid balance hits zero, credits pause and every API key on that billing account returns HTTP 402 until you top up.
  - **Prepaid money expires too**: Prepaid credit expires 12 months after purchase, isn't refundable and only pays for the Gemini API; billing runs about 10 minutes behind, so batch jobs and agents can overshoot the balance or a project spend cap.

  ## Regions and account limits

  - **Personal accounts only**: Google AI plans are only for personal Google Accounts, not Workspace; the credit is claimed with the primary subscriber's personal @gmail.com account.
  - **No family sharing**: Google One help says the Developer Program premium benefit can't be shared with your family group; each account gets one grant, usable on one billing account.
  - **Mainland China**: Mainland China isn't on the Gemini Help Center's list of places where Google AI Pro and Ultra are sold, nor on the Gemini API and AI Studio available-regions list.
  - **Hong Kong and Macau**: Both are on the Pro and Ultra list but not on the Gemini API and AI Studio available-regions list.

  ## FAQ

  - **How much does each plan give?**: Google AI Pro gives $10 of Cloud credit a month, Ultra 5x gives $40 and Ultra 20x gives $100; AI Plus gets none. Each grant is valid for 12 months from issue.
  - **Does the credit arrive automatically?**: No. You have to create a Google developer profile and link a billing account first, and months before that are not backdated. Gemini API use also requires at least $5 of prepaid balance.
  - **Is upgrading to Pro worth it for the credit?**: Usually not. The credit is roughly half the monthly fee, so it only pays off if you already subscribe and use the API. Upgrading just for the credit trades cash for expiring cloud credit.

  ## Caveats and open questions

  > [!WARNING]
  > **Once the credit is gone, it's your money**: AI Studio says requests keep working after the credit runs out and are charged to your prepaid balance; set a project spend cap and leave auto-reload off if you don't want to spend more.

  - **Student offers and trials**: A student offer that gives AI Plus includes no credits, per Google; whether a free student AI Pro plan or a Google One trial gets the credit isn't stated, so it's unverified.
  - **Hong Kong and Macau users**: Whether users there can claim through the Cloud console or the benefits page and spend the credit on other Cloud products, without AI Studio, is unverified.
  - **Generative AI and the exclusions list**: The general Discount Exclusions list includes Generative AI, while the benefits FAQ names the Gemini API and Agent Platform; whether generative AI SKUs beyond the Gemini API are covered is unverified.
  - **Developer Program region table**: The Developer Program's available-regions page was last updated on 5 May 2025, before the benefit moved to Google AI plans; which countries can claim premium benefits is unverified.

  ## Related on this site

  - [Google AI Studio: monthly Cloud credits for subscribers, $10 on Pro and $40/$100 on Ultra](/en/d/google-ai-studio-monthly-credits/): Requirements, steps and risks.
  - [Google AI student plan: 12 months free](/en/d/google-ai-student/): Pro or Plus by country, verification and renewal.
  - [Gemini API free tier: Gemini 4 Live and Hydrogen at $0](/en/d/gemini-api-free-tier-gemini-4-live/): The free tier that needs no plan or card.
  - [Google Cloud $300 for new customers / 90 days](/en/d/gcp-300-credit/): The welcome credit, which can't pay for the Gemini API.
  - [Free AI API credits in 2026](/en/guides/free-ai-api-credits/): Free model and search API credits with no subscription.
  ## Sources

  - [Google Developer Program Benefits FAQ](https://developers.google.com/profile/help/benefits): $10, $40 and $100 by plan, issue dates, USD grants, 12-month expiry, eligible products and billing account settings.
  - [Google Developer Program FAQ](https://developers.google.com/profile/help/faq): No retroactive grants, no stacking across subscriptions, cancelling legacy Premium, and how Prepay balances interact with credits.
  - [Google AI plans](https://aistudio.google.com/docs/google-ai-plans): Claiming in AI Studio, primary subscriber only, none on Plus, separate from Google One AI credits.
  - [Unlock Monthly API Credits Directly in AI Studio with Google AI Plans](https://aistudio.google.com/learn/claim-google-ai-plan-credits-in-ai-studio): The claim walkthrough, why $5 is needed, what happens when credits run out, and family members.
  - [Billing](https://ai.google.dev/gemini-api/docs/billing): $5 minimum Prepay, 12-month non-refundable credit, 402 at zero balance, billing latency and the $300 welcome credit exclusion.
  - [Claim your Google Cloud Credits in Google AI Studio](https://blog.google/innovation-and-ai/technology/developers-tools/google-cloud-credits-gdp-ai-studio/): 13 Nov 2026 announcement of claiming inside AI Studio, with 12-month validity and stacking.
  - [Google AI plans](https://one.google.com/about/google-ai-plans/): The Developer Program credit row in the plan table, and the personal-accounts-only rule.
  - [Get more out of Gemini](https://gemini.google/subscriptions/): US prices: Plus $4.99, Pro $19.99, Ultra $99.99 or $199.99.
  - [Use Google AI Pro benefits](https://support.google.com/googleone/answer/14534406): The Developer Program premium benefit can't be shared with the family group.
  - [Google AI plans availability](https://support.google.com/gemini/answer/16275805): Where Google AI Plus, Pro and Ultra are sold.
  - [Available regions for Google AI Studio and Gemini API](https://ai.google.dev/gemini-api/docs/available-regions): Where the Gemini API and AI Studio are available.
  - [Discount Exclusions](https://cloud.google.com/skus/exclusions): Standard exclusions for Google Cloud promotional credits.
---
很多人订 Google AI Pro 或 Ultra 是为了 Gemini 应用和 5TB 云端空间，却没注意方案表里还有一行「Google 开发者计划高级权益」：每个月发一笔 Google Cloud 额度，可以拿去付 Gemini API 这类按量计费的开销。这笔钱不会自动到账，要先建开发者资料、再绑结算账号领取。

## 先说结论：订阅附带的额度，要自己领、要先预充

- **给什么**：Google AI Pro 每月 $10，Ultra 5x 每月 $40，Ultra 20x 每月 $100 的 Google Cloud 额度；AI Plus 没有。每笔自发放起 12 个月有效。见「第一步」。
- **适合谁**：已经在订 Pro 或 Ultra、又想用 Gemini API 写脚本、接编程工具或做小应用的人；只为这笔额度去订阅不划算，额度只占月费的一半左右。见「第三步」。
- **最大的坑**：建开发者资料之前的月份不补发；用在 Gemini API 上须先往结算账号预充至少 $5，预充余额归零时额度也停用。见「第二步」「第四步」。

## 第一步：先看你的方案每月给多少

金额取自开发者计划权益 FAQ 与 Google One 方案表；月费为美区价格。

额度一律以美元发放，领取时按当时汇率换算成结算账号币种；其他地区月费以当地订阅页为准。

- **Google AI Plus**：每月 Cloud 额度：无；美区月费：$4.99/月；说明：官方写明 Plus 不含开发者计划额度
- **[Google AI Pro](/d/google-ai-studio-monthly-credits/)**：每月 Cloud 额度：$10；美区月费：$19.99/月；说明：年付 $199.99（Google One 方案页）
- **[Google AI Ultra 5x](/d/google-ai-studio-monthly-credits/)**：每月 Cloud 额度：$40；美区月费：$99.99/月；说明：Ultra 只能按月付
- **[Google AI Ultra 20x](/d/google-ai-studio-monthly-credits/)**：每月 Cloud 额度：$100；美区月费：$199.99/月；说明：升级方案后月额度自动提高

开发者计划本身免费，原来单独收费的 Premium 与 Enterprise 订阅已停售；现在想拿高级权益，官方只给 Google AI Pro、Ultra 5x、Ultra 20x 这一条路。还挂着旧版独立 Premium 的人，官方写明要先取消旧订阅，才能领 Google One 方案带的额度。

## 第二步：在 AI Studio 里一次领完

2026-11-13 起领取流程并进了 Google AI Studio；下面只标出要留神的节点。

1. 用订阅 Pro 或 Ultra 的那个个人 @gmail.com 账号登录 Google AI Studio；必须是主订阅人，家庭组成员领取会报错。
2. 点左侧菜单的领取额度入口；还没有开发者资料的，同一个对话框会顺手建好。
3. 选一个 Cloud 项目和 API 密钥（也可以用自动建好的默认项目），再点设置结算，关联或新建 Cloud 结算账号；Prepay 账号要先买至少 $5 的预充额度。
4. 同意开发者计划条款后点领取，保留「以后的额度自动用到这个结算账号」的勾选，之后每月不用再手动领。
5. 把付费 API 密钥接到 AI Studio 或自己的程序里；余额、到期日和用量在 AI Studio 的 Billing 页查看。
6. 要交给编程智能体或批处理长时间跑，先在 Spend 页给项目设每月支出上限。

> [!NOTE]
> **不用 AI Studio 也能领**：在开发者计划的权益页 me.developers.google.com/benefits 也能选结算账号领取，勾「Always use this billing account」即每月自动入账；如果页面给的是兑换码，就到 Cloud 控制台的 Billing → Redeem 页粘贴。下拉列表里看不到结算账号，说明当前账号缺 billing.accounts.redeemPromotion 权限，要找结算管理员授权。

## 第三步：确认能花在哪，不能花在哪

这是一笔 Google Cloud 促销额度，不是 Gemini 应用里的用量。

- **能付**：权益 FAQ 写明可用于 Google Cloud 与 Google Maps Platform 产品，点名 Gemini API、Google AI Studio、Firebase、Gemini Enterprise Agent Platform 和 Maps API；在 AI Studio 里订阅配额用完后，也可以改走付费密钥继续用。
- **标准排除项**：受 Google Cloud 促销额度通用的 Discount Exclusions 约束，例如承诺使用折扣、Spot 实例、Marketplace、第三方授权和技术支持费。
- **不加 Gemini 应用与 Antigravity 配额**：Google One 的 AI credits 是另一套消费级额度，AI Studio 文档写明两者不重叠；订阅自带的每日配额也只在 AI Studio 网页内有效，Cloud 额度只抵扣付费 API 密钥的请求。
- **不能叠加、不能转移**：多个订阅账号的额度不能合并到同一个结算账号；已领到某个结算账号的额度不能再挪到别的账号。
- **别和 $300 欢迎额度混**：Google Cloud 新客的 $300 欢迎额度，2026-03-02 之后开的结算账号不能付 Gemini API 与 AI Studio；订阅附带的这笔开发者计划额度则可以。

## 第四步：12 个月、不回溯与 $5 预充

- **每笔 12 个月**：每月那笔额度自发放日起 12 个月内有效，月与月之间可以累积，系统先扣最早到期的；满一年仍没用完的部分作废，不能再顺延。
- **不回溯**：只有建好开发者资料之后才开始发，不论订阅从哪天开始；早订阅、晚建资料，中间的月份拿不到。
- **发放日按首次领取算**：每月发放日是首次在开发者计划领取并激活权益那天的月度周年日，不是自然月初，也不是 Google One 扣费日。
- **先预充 $5**：Gemini API 的 Prepay 结算账号要先有自己的余额，促销额度才会被扣；额度先扣，预充的钱后扣。预充余额一旦归零，额度暂停使用，该结算账号下所有 API 密钥返回 HTTP 402，直到再充值。
- **预充的钱也会过期**：预充额度购买后 12 个月到期、不退款，且只能用于 Gemini API；计费约有 10 分钟延迟，批处理和智能体任务可能超出余额或项目支出上限。

## 地区与账号限制

- **只限个人账号**：Google AI 方案只卖给个人 Google 账号，Workspace 账号不能订；领额度要用主订阅人的个人 @gmail.com 账号。
- **不能家庭共享**：Google One 帮助写明开发者计划高级权益不能分享给家庭组成员；一个账号只发一份，只能用到一个结算账号。
- **中国大陆**：Gemini 帮助中心列出的 Google AI Pro / Ultra 可订地区里没有中国大陆；Gemini API 与 AI Studio 的可用地区列表里也没有中国大陆。
- **香港与澳门**：两地在 Pro / Ultra 可订地区里，但不在 Gemini API 与 AI Studio 的可用地区列表里。

## 常见问题

- **每档订阅每月给多少？**：Google AI Pro 每月 $10，Ultra 5x 每月 $40，Ultra 20x 每月 $100 的 Google Cloud 额度，AI Plus 没有；每笔自发放起 12 个月有效。
- **额度会自己到账吗？**：不会。要先建 Google 开发者资料、把结算账号绑上才能领，建资料之前的月份不补发；用于 Gemini API 还须往结算账号预充至少 $5。
- **为了这笔额度升级 Pro 划算吗？**：一般不划算。额度只占月费的一半左右，本来就在订 Pro 或 Ultra、又用得上 API 的人才值得；只为额度订阅，等于用现金换有限期的云额度。

## 提醒与待核实

> [!WARNING]
> **额度用完就开始花真钱**：AI Studio 写明额度用完后请求照常执行，改从预充余额里扣；不想多花，就先设项目支出上限，也别开自动充值。

- **学生版与试用期**：学生优惠如果给的是 AI Plus，按官方说法不含额度；学生免费 AI Pro 与 Google One 试用期是否发这笔额度，官方未写明，待核实。
- **香港 / 澳门用户**：能订方案、但 AI Studio 不在当地开放时，能否改从 Cloud 控制台或开发者计划权益页领取并花在其他 Cloud 产品上，待核实。
- **生成式 AI 与排除项**：Discount Exclusions 通用列表里有「Generative AI」一项，而权益 FAQ 又点名可付 Gemini API 与 Agent Platform；Gemini API 以外的生成式 AI SKU 能否抵扣，待核实。
- **开发者计划地区表**：开发者计划的可用地区页最后更新于 2025-05-05，早于权益并入 Google AI 方案；各地能否领高级权益以领取页面为准，待核实。

## 站内相关

- [Google AI Studio 订阅者每月领 Google Cloud 额度：Pro $10、Ultra $40/$100](/d/google-ai-studio-monthly-credits/)：领取条件、步骤与风险提示。
- [Google AI 学生计划：12 个月免费](/d/google-ai-student/)：各地区送的是 Pro 还是 Plus、认证方式与到期续费。
- [Gemini API 免费层：Gemini 4 Live 与 Hydrogen 输入输出 $0](/d/gemini-api-free-tier-gemini-4-live/)：不订阅、不绑卡也能用的免费层。
- [Google Cloud 新客 $300/90 天](/d/gcp-300-credit/)：新客欢迎额度，不能付 Gemini API。
- [2026 免费 AI API 额度](/guides/free-ai-api-credits/)：不用订阅的模型与搜索 API 免费额度。

## 来源与参考

- [Google Developer Program Benefits FAQ](https://developers.google.com/profile/help/benefits)：各档 $10/$40/$100、发放日、美元计价、12 个月到期、适用产品与结算账号设置。
- [Google Developer Program FAQ](https://developers.google.com/profile/help/faq)：不回溯、不可多订阅叠加、旧版 Premium 须先取消、Prepay 余额与额度的关系。
- [Google AI plans](https://aistudio.google.com/docs/google-ai-plans)：AI Studio 内领取步骤、仅主订阅人、Plus 不含额度、与 Google One AI credits 不重叠。
- [Unlock Monthly API Credits Directly in AI Studio with Google AI Plans](https://aistudio.google.com/learn/claim-google-ai-plan-credits-in-ai-studio)：领取向导、$5 预充原因、额度用完后的扣费与家庭成员规则。
- [Billing](https://ai.google.dev/gemini-api/docs/billing)：Prepay 最低 $5、12 个月到期不退、余额为零返回 402、计费延迟与 $300 欢迎额度不适用。
- [Claim your Google Cloud Credits in Google AI Studio](https://blog.google/innovation-and-ai/technology/developers-tools/google-cloud-credits-gdp-ai-studio/)：2026-11-13 宣布领取流程并入 AI Studio，说明 12 个月有效与逐月累积。
- [Google AI plans](https://one.google.com/about/google-ai-plans/)：方案对比表中的开发者计划额度一行，以及仅限个人账号的说明。
- [Get more out of Gemini](https://gemini.google/subscriptions/)：美区月费：Plus $4.99、Pro $19.99、Ultra $99.99 / $199.99。
- [Use Google AI Pro benefits](https://support.google.com/googleone/answer/14534406)：开发者计划高级权益不能分享给家庭组成员。
- [Google AI plans availability](https://support.google.com/gemini/answer/16275805)：Google AI Plus、Pro、Ultra 的可订地区列表。
- [Available regions for Google AI Studio and Gemini API](https://ai.google.dev/gemini-api/docs/available-regions)：Gemini API 与 AI Studio 的可用地区列表。
- [Discount Exclusions](https://cloud.google.com/skus/exclusions)：Google Cloud 促销额度的通用排除项。
