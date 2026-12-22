---
title: "AWS 免费额度怎么再领 $100？7 选 5 拿满 $200 实操与避坑指南"
url: aws-free-tier-extra-100-credits
description: "AWS 新增 Amplify、DynamoDB 新手任务：注册拿 $100 后，7 选 5 再赚 $100，最多 $200。附省钱组合、资格红线与清理清单，避开到期坑。"
category: cloud
date: 2026-12-09T23:50
verified: 2026-12-09
draft: false
lang: both
read_note: "AWS What's New（2026-12-07 公告）、Earning additional credits 与 Choosing a plan 文档、AWS Free Tier FAQs、AWS Free Tier 首页，以及 Budgets / DynamoDB / Lambda / Amplify / RDS 定价页，2026-12-09 逐页实读；活动额度的有效期官方 FAQ 与 RDS 定价页写 12 个月、通用问答写 6 个月，本文按“以控制台显示的到期日为准”处理。"
deal: aws-free-tier-200-credits
deals:
  - aws-amplify-basic-free
related_guides:
  - cloud-free-tier-comparison
title_en: "AWS Free Tier: How to Earn the Extra $100 Credits — Pick 5 of 7 Tasks Safely (2026)"
description_en: "AWS added Amplify and DynamoDB tasks to its Free Tier. Pick 5 of 7 to earn the extra $100 safely: cheapest combos, eligibility traps and cleanup."
answer_en: "AWS gives $100 in credits at sign-up plus up to $100 more for finishing 5 of its 7 Free Tier activities ($20 each), so $200 in total. The cheap five are AWS Budgets, DynamoDB, Lambda, the Bedrock playground and EC2; leaving Amplify and RDS alone keeps the bill at zero. Activating advanced features, joining AWS Organizations or setting up a Control Tower landing zone voids the rest, and the activities have to be finished within 6 months. Checked 9 December 2026."
read_note_en: "AWS What's New (7 December 2026), the Earning additional credits and Choosing a plan docs, the AWS Free Tier FAQs, the Free Tier page and the Budgets, DynamoDB, Lambda, Amplify and RDS pricing pages, all read on 9 December 2026; AWS states 12 months for activity credits in the FAQ and on the RDS pricing page but 6 months in its general answer, so this guide follows the console's expiry date."
related_guides_en:
  - alwaysdata-free-plan
body_en: |
  AWS added two activities to its Free Tier program on 7 December 2026: AWS Amplify and Amazon DynamoDB. On top of the $100 new customers get at sign-up, you can now complete any five of seven activities for $20 each and pick up the extra $100, up to $200 in all. This guide goes in the order that matters: the rules, which five to pick, what voids your eligibility, how to confirm the credits and their expiry date, and what to clean up afterwards.

  ## The short answer: pick the five that cost least to run

  - **What you can get**: $100 at sign-up plus up to $100 from activities (5 x $20), so $200 in total. See Step 1.
  - **The cheapest five**: AWS Budgets, DynamoDB, Lambda and the Bedrock playground first, EC2 as the fifth; leave Amplify and RDS alone if you can. See Step 2.
  - **Three actions void the rest**: activating advanced features, joining AWS Organizations and setting up an AWS Control Tower landing zone, and the activities have to be finished within 6 months. See Step 3.
  - **Expiry and clean-up**: AWS states 12 months from account creation for activity credits, but a Free plan closes at 6 months anyway, so trust the date your console shows; then clean up per the checklist. See Steps 4 and 5.

  ## Step 1: the rules are a handful of numbers

  There is one place to start: the Explore AWS widget on the AWS Console Home dashboard, with the filter set to "Earn AWS credits", lists all seven activities.

  - **$20 each**: each completed activity adds $20 in credits, which go against future bills.
  - **Capped at $100**: only five of the seven pay out; after that you can still finish the rest for practice, but no more credits arrive.
  - **New customers only**: both the Free account plan and the Paid account plan qualify, but anyone who has had an AWS account before does not.
  - **Six months to finish**: activities have to be completed within 6 months of opening the account, and each one also carries its own complete-by date in the Explore AWS widget.
  - **The credit is not instant**: AWS says it can take up to 30 minutes to appear on the Credits page, so do not refresh straight away.

  ### What the two new activities involve

  - **Amplify**: launch a React, Next.js, Astro or Nuxt app with a managed database and user sign-in, deploying from Git, a zip file or an AI agent.
  - **DynamoDB**: create a table and go through the basic settings of a serverless NoSQL database.

  ## Step 2: which five of the seven to pick

  The only criterion is how much the activity itself costs to run and whether it leaves something running afterwards. The order below is our own reading of the pricing pages, cheapest to dearest; the activity names are the official ones.

  - **Suggested · Set up a cost budget (AWS Budgets), $20**: budget monitoring is free, the first two action-enabled budgets are free and each later one costs $0.10 a day.
  - **Suggested · Create a DynamoDB table (new), $20**: the monthly free tier covers 25 GB of storage, 25 read and 25 write capacity units and roughly 200 million requests, so an idle table costs almost nothing. The free tier counts provisioned capacity; an on-demand table is billed per request instead.
  - **Suggested · Create a Lambda web app, $20**: 1 million requests and 400,000 GB-seconds a month are free.
  - **Suggested · Try a foundation model in the Bedrock playground, $20**: you pay per token, so a handful of test prompts costs cents.
  - **Fifth · Launch an EC2 instance, $20**: billed by the second, and AWS requires you to terminate the instance to earn the credit.
  - **Optional · Deploy a full-stack app with Amplify (new), $20**: the Basic plan is $0 a month and pauses when the plan's monthly allowance runs out (that allowance, not these credits), but the activity page warns that service charges may be deducted from your credits.
  - **Last · Create an RDS database, $20**: the instance runs by the hour, and accounts created after 15 July 2025 no longer get the old 750 free hours, so the credits cover it.

  ### Why EC2 is the fifth pick

  AWS describes this activity in its own words: "you launch an instance and then terminate (delete) it to receive credits". The instance costs money for every hour it exists, so terminate it as soon as the activity is marked complete, then check for unattached EBS volumes and unassociated Elastic IP addresses, which are billed separately.

  ### Why Amplify and RDS come last

  These two are the ones that leave a bill behind: Amplify needs the app and its backend environment deleted, and RDS needs the instance deleted without retaining automated backups. Now that the list has grown from five activities to seven, filling five slots no longer means taking a heavy database you will not use.

  ## Step 3: three rules to clear before you start

  The first two decide eligibility; the third decides how long the credits last.

  ### These three actions void the remaining activities

  The note in the official documentation is explicit: once you do any of the following, you cannot earn credits from activities any more.

  1. Activate advanced features.
  2. Join AWS Organizations.
  3. Set up an AWS Control Tower landing zone.

  ### Joining Organizations also ends the Free plan

  The Choosing a plan page adds a second consequence: a Free plan automatically upgrades to a Paid plan if you join AWS Organizations, set up an AWS Control Tower landing zone, join the AWS Partner Network or create a Professional Services contract, among a few other cases, and after that anything beyond the free amounts is billed. So these actions do not just cost you the remaining activity credits; they end the free period itself.

  ### So when do the credits expire?

  AWS's own pages give three answers:

  - **The Free plan itself**: it ends six months after you open the account, or when the credits run out, whichever comes first; the account then closes, and upgrading to a Paid plan within 90 days restores it with the remaining credits.
  - **Activity credits**: the activities section of the Free Tier FAQ says 12 months from the date you create the account, and the RDS pricing page says credits are valid for up to 12 months.
  - **The general FAQ answer**: still says six months from account creation.

  The short version: on a Free plan the account closes at six months, so the 12 months only matters on a Paid plan account, whether you chose Paid at sign-up or upgraded before the Free plan expired, and the per-credit expiry date in your own console is the one that counts.

  ## Step 4: confirm the credits and the exact expiry date

  Where you look depends on which sign-up you went through:

  - **New sign-up experience, October 2026 onwards**: open AWS Settings, then Billing, and click the "Credits remaining" amount in the Current Plan container to see each $100 and $20 credit with its expiry date.
  - **Older accounts**: open the AWS Billing and Cost Management console and choose Credits for the same detail.

  ## Step 5: the clean-up checklist once $100 is in

  Once the five $20 credits show on the Credits page, clear out anything you do not want to keep:

  - **EC2**: terminate the test instance (Instance state, Terminate) and check Volumes and Elastic IPs for leftovers.
  - **DynamoDB and Lambda**: delete test tables (Delete table) and any function you are not debugging, so nothing calls them on a schedule.
  - **Amplify and RDS, if you used them**: delete the Amplify app and backend environment, and delete the RDS instance without ticking retained automated backups.
  - **Keep AWS Budgets**: the budget from your first activity makes a good guard rail, set to email you at $1 to $5 a month.

  ## FAQ

  - **Can I earn $140 by finishing all seven?**: No. Each activity pays $20 but the total is capped at $100, which is five activities; the rest are practice only.
  - **Are the credits valid for 6 months or 12?**: It depends on the plan. A Free plan ends at six months; activity credits are stated as 12 months from account creation, while the general FAQ still says six, so go by the expiry date in your console.
  - **Why finish the activities before joining AWS Organizations?**: Joining an organization or setting up a Control Tower landing zone stops any further activity credits immediately, and a Free plan is upgraded to a Paid plan, where usage beyond the free amounts is billed.

  ## Caveats and open questions

  - **AWS does not say the same thing twice**: the activities FAQ and the RDS pricing page say 12 months; the general and advanced-features answers still say six. This guide follows the console rather than picking one.
  - **Deadlines live in the console**: each complete-by date appears in the Explore AWS widget, and the documentation publishes no single date.
  - **The cost ranking is a ranking, not a quote**: which task to pick is our reading of the pricing pages, not an official order, and what you actually spend depends on region, instance size and plan, so check the pricing pages and your bill.
  - **Not available in the China regions**: AWS says Free Tier credits and the plan choice are not offered in China (ZHY) and China (BJS).

  ## Sources

  - [AWS What's New: new Free Tier activities](https://aws.amazon.com/about-aws/whats-new/2026/12/free-tier-credits-amplify-dynamodb/)
  - [Earning additional credits](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier-plans-activities.html)
  - [Choosing a plan](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier-plans.html)
  - [AWS Free Tier FAQs](https://aws.amazon.com/free/free-tier-faqs/)
  - [AWS Free Tier](https://aws.amazon.com/free/)
  - [AWS Budgets pricing](https://aws.amazon.com/aws-cost-management/aws-budgets/pricing/)
  - [Amazon DynamoDB pricing](https://aws.amazon.com/dynamodb/pricing/)
  - [AWS Lambda pricing](https://aws.amazon.com/lambda/pricing/)
  - [Amazon EC2 On-Demand pricing](https://aws.amazon.com/ec2/pricing/on-demand/)
  - [Amazon Bedrock pricing](https://aws.amazon.com/bedrock/pricing/)
  - [AWS Amplify pricing](https://aws.amazon.com/amplify/pricing/)
  - [Amazon RDS pricing](https://aws.amazon.com/rds/pricing/)
---
AWS 在 2026 年 12 月 7 日给免费额度加了两个新手任务：AWS Amplify 和 Amazon DynamoDB。注册拿到 $100 之后，新用户还能从 7 个任务里任选 5 个、每个 $20，额外领取最多 $100，把总额凑到 $200。下面按「看懂规则、挑任务、避开作废资格的操作、确认到账与到期日、做完清理」的顺序写，目标是不多花一分钱，把额外那 $100 领完。

## 先说结论：先挑不烧额度的 5 项

- **能拿多少**：开户 $100，活动最多再拿 $100（5 项 × $20），合计最多 $200。见第一步。
- **省钱的 5 项**：AWS Budgets、DynamoDB、Lambda、Bedrock playground 先做，EC2 收尾，Amplify 和 RDS 能不碰就不碰。见第二步。
- **三种操作别做**：激活高级功能、加入 AWS Organizations、部署 AWS Control Tower landing zone；任务还要在开户后 6 个月内做完。见第三步。
- **到期日和收尾**：活动额度官方写开户起 12 个月，但 Free plan 本身 6 个月就关户，以控制台显示的到期日为准；拿满后按清单删资源。见第四、五步。

## 第一步：规则其实只有几个数字

入口只有一个：控制台首页（Console Home）的 Explore AWS 部件，把筛选条件选成「Earn AWS credits」，7 项任务就都在里面。

- **每项 $20**：完成一项发 $20 额度，之后自动抵扣账单。
- **封顶 $100**：7 项最多只算 5 项的钱；拿满后还能把剩下的做完练手，但不再发额度。
- **新客限定**：Free account plan 与 Paid account plan 的新用户都能参加，有过 AWS 账号的不算。
- **限时 6 个月**：任务要在开户起 6 个月内完成，每项还有自己的 complete by date，只在 Explore AWS 部件里显示。
- **到账要等**：官方说额度最多 30 分钟才出现在 Credits 页，做完不用立刻刷新。

### 两个新任务分别做什么

- **Amplify**：用 React、Next.js、Astro 或 Nuxt 起一个全栈应用，活动里会建托管数据库和登录，再从 Git、zip 包或 AI agent 部署。
- **DynamoDB**：建一张表，走一遍无服务器 NoSQL 数据库的基础设置。

## 第二步：7 个任务怎么挑 5 个

判断标准只有一条：任务本身要花多少费用，以及做完会不会留下一直跑着的资源。下面是本站按定价页估的顺序，从省到贵（不是官方排序），任务名用官方原文：

- **建议做 · 设置成本预算（AWS Budgets）$20**：预算监控本身免费，带 action 的预算前两个也免费，之后每个每天 $0.10。
- **建议做 · 建 DynamoDB 表（12/7 新增）$20**：每月免费档 25 GB 存储、25 个读和 25 个写容量单位、约 2 亿次请求，建完不跑高频读写几乎为零。免费档按预置容量算，建表选按需模式则按请求计费。
- **建议做 · 建 Lambda Web 应用 $20**：每月 100 万次请求 + 40 万 GB-秒免费。
- **建议做 · Bedrock playground 试基础模型 $20**：按 token 计费，只试几条提示词就是几分钱。
- **第五笔 · 启动 EC2 实例 $20**：按秒计费，官方要求启动后再终止（terminate）才算完成。
- **可选 · 部署 Amplify 全栈应用（12/7 新增）$20**：Basic 套餐 $0/月，套餐的月用量用尽就暂停到下月（这里指套餐用量，不是这 $200 额度），但活动页提示可能产生服务费、从额度里扣。
- **放最后 · 建 RDS 数据库 $20**：实例按小时跑，2025-07-15 之后注册的账户没有旧的 750 小时免费，全靠额度抵扣。

### 为什么把 EC2 放第五笔

官方对这项的说明是「启动一台实例，然后终止（删除）它，才能拿到额度」。实例开着就在花钱，任务一标完成就 terminate，再顺手看一眼有没有没挂载的 EBS 卷和没释放的弹性 IP（这两项单独计费）。

### 为什么 Amplify 和 RDS 排最后

这两项最容易留下看不见的月费：Amplify 要删掉 App 和它建的后端环境，RDS 要删实例，删的时候别保留自动备份。任务从 5 项变成 7 项之后，凑满 5 项已经不必再挑自己用不上的重型数据库。

## 第三步：动手前先过三条红线

前两条管资格，第三条管额度能用到什么时候。

### 三件事会让剩余任务立刻作废

官方文档的 Note 写明，出现下面任一情况后，就不能再靠任务赚额度：

1. 激活高级功能（activate advanced features）；
2. 加入 AWS Organizations；
3. 部署 AWS Control Tower landing zone。

### 加入 Organizations 还会顺手结束 Free plan

官方 Choosing a plan 文档还有第二层后果：Free plan 在加入 AWS Organizations、部署 Control Tower landing zone、加入 AWS Partner Network、创建 Professional Services 合同等情况下会自动升级成 Paid plan，之后超出免费部分就开始按量计费。所以这两件事的代价不只是剩下的活动额度，而是连免费期一起没了。

### 额度到底什么时候到期

这个问题 AWS 自己的页面给了三个说法：

- **Free plan 本身**：开户起 6 个月，或额度用完，先到者结束；到期后账户自动关闭，90 天内升级 Paid plan 可恢复并继续用剩余额度。
- **活动赚的额度**：Free Tier FAQ 的活动问答写「开户起 12 个月」，RDS 定价页写「最长 12 个月」。
- **同一份 FAQ 的通用问答**：仍写「开户起 6 个月」。

一句话版本：Free plan 下账户 6 个月就关，12 个月只对 Paid plan 账户有意义（开户就选 Paid，或 Free 到期前升级）；哪条真正生效，看控制台 Credits remaining 里每笔额度自己的到期日。

## 第四步：确认到账、查到准确到期日

看哪里取决于你走的是哪一批注册：

- **2026 年 10 月新版注册的账户**：打开 AWS Settings → Billing，在 Current Plan 区块点「Credits remaining」金额，每笔 $100 / $20 的到账状态和过期日期都在里面。
- **旧版注册的账户**：进 AWS Billing and Cost Management Console，左侧点 Credits 看明细。

## 第五步：拿满 $100 后的清理清单

5 笔 $20 都在 Credits 页确认在账后，按顺序清一遍：

- **EC2**：选中测试实例，Instance state → Terminate；再看一眼 Volumes 和 Elastic IPs 有没有剩下的。
- **DynamoDB / Lambda**：测试用的表（Delete table）和不再调试的函数删掉，免得被定时任务意外调用。
- **Amplify / RDS（如果选了）**：Amplify 删掉整个 App 和后端环境；RDS 删实例，删的时候别勾「保留自动备份」。
- **AWS Budgets 留着**：第一个任务做的预算正好当护栏，设成每月 $1–$5 的邮件提醒。

## 常见问题

- **7 项全做完能拿 $140 吗？**：不能。每项 $20，但活动额度封顶 $100（5 项），做完剩下的只算练手，不再发额度。
- **额度有效期是 6 个月还是 12 个月？**：看账户计划。Free plan 本身 6 个月结束；活动赚的额度官方写开户起 12 个月，但同一份 FAQ 的通用问答仍写 6 个月，以控制台显示的到期日为准。
- **为什么建议先做完任务再考虑 AWS Organizations？**：加入 Organizations 或部署 Control Tower landing zone 后，剩余任务立刻不能再赚额度；Free plan 还会自动升级成 Paid plan，超出免费部分开始计费。

## 提醒与待核实

- **12 个月官方自己没说圆**：活动问答和 RDS 定价页写 12 个月，通用问答和高级功能问答仍写 6 个月；本文按「以控制台为准」写，不替你二选一。
- **截止日看控制台**：每项的 complete by date 在 Explore AWS 部件里能看到，官方文档没有公布统一日期。
- **费用高低只是排序**：必选、备选是本站按定价页给的判断，不是官方排序；具体扣多少取决于区域、规格和套餐，实际以定价页与账单为准。
- **中国区没有这套额度**：Free Tier 额度与账户计划选择不在中国区（ZHY、BJS）提供。

## 来源与参考

- [AWS What's New：Free Tier 新增 Amplify 与 DynamoDB 任务](https://aws.amazon.com/about-aws/whats-new/2026/12/free-tier-credits-amplify-dynamodb/)
- [Earning additional credits（7 项任务与资格 Note）](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier-plans-activities.html)
- [Choosing a plan（Free / Paid plan 与自动升级）](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier-plans.html)
- [AWS Free Tier FAQs（到期、到账时间、区域）](https://aws.amazon.com/free/free-tier-faqs/)
- [AWS Free Tier 首页](https://aws.amazon.com/free/)
- [AWS Budgets 定价](https://aws.amazon.com/aws-cost-management/aws-budgets/pricing/)
- [Amazon DynamoDB 定价（免费额度）](https://aws.amazon.com/dynamodb/pricing/)
- [AWS Lambda 定价（免费额度）](https://aws.amazon.com/lambda/pricing/)
- [Amazon EC2 按需定价](https://aws.amazon.com/ec2/pricing/on-demand/)
- [Amazon Bedrock 定价](https://aws.amazon.com/bedrock/pricing/)
- [AWS Amplify 定价（Basic 套餐）](https://aws.amazon.com/amplify/pricing/)
- [Amazon RDS 定价（Free tier 段）](https://aws.amazon.com/rds/pricing/)
