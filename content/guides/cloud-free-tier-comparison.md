---
title: "AWS/Azure/GCP/Oracle 免费额度对比（2026）"
url: cloud-free-tier-comparison
description: "AWS、Oracle、Azure、Google Cloud 三种「免费」别混：永久免费、试用额度、初创额度门槛各不同，逐项对官方数字，写清哪些要转付费账户。"
category: cloud
date: 2026-12-05
verified: 2026-12-05
draft: false
read_note: "四家官方页面，2026-12-05 读取；未写明的标待核实。"
title_en: "AWS vs Azure vs Google Cloud vs Oracle: Free Tiers 2026"
description_en: "Three things are called free at AWS, Azure, Google Cloud and Oracle: always-free, trials and startup credits, with the conditions that decide which you get."
answer_en: "Three different things are called free: always-free allowances (Oracle gives the most storage and outbound traffic, Google Cloud one e2-micro in three US regions), trial credits (Google Cloud $300 for 90 days, Oracle $300 for 30 days, Azure $200 for 30 days, AWS up to $200 over 6 months) and startup credits. AWS and Azure keep their always-free resources only on a paid account, while Azure for Students gives $100 with no card. Checked 5 December 2026."
read_note_en: "The four providers' official pages, read 5 Dec 2026; anything not stated is marked unverified."
body_en: |
  "Free" at the big four clouds means three different things: always-free allowances that don't expire, trial credits for new accounts, and startup credits you apply for as a company. Their rules and time limits differ a lot.

  ## The short answer: know which kind of free

  - **Always free**: On the published numbers, Oracle Always Free gives the most storage and outbound traffic; Google Cloud gives one e2-micro in three US regions; Azure and AWS mostly offer monthly allowances on managed services, and both need a paid account to keep them long term. See Step 1.
  - **Trial credits**: Google Cloud $300 for 90 days, Oracle $300 for 30 days, Azure $200 for 30 days, AWS up to $200 over 6 months; full-time university students also get Azure for Students $100 with no card. See Step 2.
  - **Startup credits**: AWS Activate, the Google for Startups Cloud Program and Microsoft for Startups all take applications on their sites; the old Oracle for Startups page now redirects, and Oracle's new Startup Growth Engine only covers countries Oracle designates. See Step 3.

  ## Step 1: always free, no expiry but with conditions

  A linked name opens our detail page; allowances reset monthly and don't roll over.

  The sign-up tag lists only what the official pages state.

  - **[Oracle Cloud Always Free](/en/d/oracle-always-free/)**: Always-free allowance: AMD and Arm compute, 200GB block storage, 10GB object storage, two 20GB Autonomous Databases, 10TB outbound traffic a month; Limits: Subject to capacity limits; accounts idle for 30+ days may be suspended; Sign-up requirements: Credit card or credit-like debit card check; no PIN debit, virtual or prepaid cards; one free account per person
  - **[Google Cloud Free Tier](/en/d/gcp-always-free-e2-micro/)**: Always-free allowance: One e2-micro, 30GB standard persistent disk, 1GB North America outbound traffic a month, plus monthly free amounts on 20+ products; Limits: e2-micro only in us-west1, us-central1 and us-east1; outbound traffic excludes China and Australia; Sign-up requirements: Active billing account; sign-up needs a card or other payment method, with a $0-1 temporary hold
  - **[Azure always-free services](/en/d/azure-free-account-200/)**: Always-free allowance: 65+ services free monthly (such as 1 million Functions requests, Cosmos DB 1,000 RU/s with 25GB); new customers also get 12 months of free amounts; Limits: A free account must move to pay-as-you-go within 30 days or when the credit runs out to keep the free services; Sign-up requirements: Phone number, non-prepaid credit or debit card, Microsoft or GitHub account; a $1 temporary hold is possible
  - **[AWS Always Free](/en/d/aws-free-tier-200-credits/)**: Always-free allowance: 30+ services free within monthly limits on both the Free and Paid plans; Limits: A Free plan account closes after 6 months or when credits run out; keeping it means upgrading to the Paid plan; Sign-up requirements: Most new customers sign up without a payment method; some are asked for one to verify identity

  App hosting: these three run your code or site rather than giving you a VPS, so they sit outside the four providers above.

  - [Railway Free plan](/en/d/railway-free-plan/): $5 of usage a month, up to 1 vCPU and 0.5 GB RAM per service, no card; sleeps after 5 to 10 minutes without outbound traffic.
  - [Fly.io Free plan](/en/d/flyio-free-plan/): Up to 3 Machines and $5 of usage a month once you add a card; go over $5 and the whole month is billed at standard prices.
  - [alwaysdata Free plan](/en/d/alwaysdata-free-plan-for-life/): €0 a month for life: 1 GB SSD, 256 MB RAM and a quarter CPU, personal use only, shared hosting.
  - [alwaysdata free for life: 1 GB / 256 MB](/en/guides/alwaysdata-free-plan/): What it runs, the personal-use rules, sign-up and backups →

  ## Step 2: trial credits, how much and for how long

  Trial credits expire whether or not you use them.

  Ordered from longest validity to shortest; the student offer is listed last.

  - **[AWS Free Tier](/en/d/aws-free-tier-200-credits/)**: Trial credit: Up to $200 ($100 at sign-up, up to $100 more for trying core services), 6 months; Limits: The account closes after 6 months or when credits run out; no charge unless you upgrade; Free plan accounts can't receive other promotional credits such as Activate; Sign-up requirements: Most new customers need no payment method
  - **[Google Cloud Free Trial](/en/d/gcp-300-credit/)**: Trial credit: $300 for 90 days; Limits: Never a paying Google Cloud, Maps or Firebase user; $300 from sign-ups on or after 16 Nov 2026 can't pay for the Gemini platform (formerly Vertex AI); Sign-up requirements: Credit card or other payment method; some countries also verify a bank account
  - **[Oracle Cloud Free Trial](/en/d/oracle-cloud-300-trial-30d/)**: Trial credit: US$300 for 30 days; Limits: The $300 is offered in select countries; after 30 days the account keeps Always Free if you do nothing; Sign-up requirements: As above: credit card or credit-like debit card, one free account per person
  - **[Azure free account](/en/d/azure-free-account-200/)**: Trial credit: $200 for 30 days; Limits: Not for Marketplace; move to pay-as-you-go within 30 days or when it runs out, or the account is disabled; one per new customer; Sign-up requirements: Phone number, non-prepaid card, Microsoft or GitHub account
  - **[Azure for Students](/en/d/azure-for-students-100/)**: Trial credit: $100 to use within 12 months; Limits: Full-time university students only, one per person; renewable yearly while a student; disabled when the credit is used unless you move to pay-as-you-go; Sign-up requirements: School email, no credit card

  ## Step 3: startup credits, applied for as a company

  All four review applications and set the amount; personal projects usually don't qualify.

  The status tag reflects what the official sites showed on 5 Dec 2026.

  - **[AWS Activate](/en/d/aws-activate-credits/)**: Credits: Founders from $1,000 up to $5,000; Portfolio up to $200,000; invite-only AI startup credits after that; Eligibility: Pre-Series B, founded within 10 years; Portfolio needs an Activate Provider Org ID; AWS account on the Paid Tier; reapplying pays only the difference; Status: Open; AWS says 5-10 business days
  - **Google for Startups Cloud Program**: Credits: Start tier $2,000; funded tiers (Scale, Scale AI) $200,000-$350,000 over two years; Eligibility: Start: founded within 2 years with a working MVP; funded tiers: verifiable Pre-Seed to Series A funding; business email on the website's domain and a billing account ID; Status: Open; most answers in 5-7 days
  - **Microsoft for Startups**: Credits: Up to $5,000 after business verification, more unlocked with sustained Azure use, up to $150,000 in total; Azure for Startups also gives new customers $1,000 with no application; Eligibility: Early-stage startups building software, even if already on another cloud; Azure for Startups credits last 90 days (180 after verification) and need a card for identity checks; Status: Open
  - **Oracle Startup Growth Engine**: Credits: USD 5,000-60,000 in OCI credits for selected companies, valid 12 months; Eligibility: Only in countries Oracle designates; legally registered tech companies subject to due diligence; Status: The old Oracle for Startups page redirects to the OCI home page; country list unverified

  ## FAQ

  - **Do all four clouds have an always-free tier?**: Yes, with different contents: Oracle Always Free has the most storage and outbound, Google Cloud gives one e2-micro in three US regions, and Azure and AWS keep theirs mostly as monthly service allowances that need a paid account to last.
  - **How big are the new-customer trials?**: Google Cloud $300 for 90 days, Oracle $300 for 30, Azure $200 for 30, and AWS up to $200 over six months. Students also get Azure for Students with $100 and no credit card.
  - **Can anyone apply for startup credits?**: No. AWS Activate, Google for Startups and Microsoft for Startups take applications, but most want a registered company or a partner referral. Oracle's old startup page redirects and its Startup Growth Engine only covers selected countries.

  ## Caveats and open questions

  - **A card check isn't a charge**: Google places a $0-1 temporary hold, Azure may place a $1 hold and Oracle runs periodic authorisation holds (usually gone in 3-5 days); Oracle doesn't take virtual, prepaid or PIN debit cards. Most new AWS customers need no payment method.
  - **Always free still needs a live account**: Google Cloud's free usage needs an active billing account; if the trial ends without an upgrade, resources stop and are deleted after a 30-day grace period. Azure free accounts and AWS Free plan accounts both need a paid account to continue.
  - **One per person**: Oracle allows one free account per person, Azure one free account per new customer, and Google one $300 credit per customer.
  - **Overage is billed at list price**: Once on a paid account, anything beyond the free limits is billed normally, and the wrong region or machine type isn't free.
  - **Startup credits aren't a yearly grant**: AWS Activate only pays the difference on a larger new application, up to a lifetime maximum; Google says eligibility changes yearly and past enrolment doesn't guarantee another; Oracle Growth Engine credits expire after 12 months.

  - [Free VPS in 2026: only Oracle and Google Cloud still give you one](/en/guides/free-vps-2026/): The machine part only: allowances, capacity, card checks and bills.

  ## Sources

  - [Free Google Cloud features and trial offer](https://docs.cloud.google.com/free/docs/free-cloud-features): The $300 90-day trial, Free Tier monthly limits and e2-micro regions.
  - [Google for Startups Cloud Program](https://cloud.google.com/startup): Start and funded tiers, what to prepare and the FAQ.
  - [Oracle Cloud Free Tier](https://www.oracle.com/cloud/free/): The $300 30-day trial, Always Free services, card types and one account per person.
  - [Oracle Startup Growth Engine terms and conditions](https://www.oracle.com/uk/artificial-intelligence/startup-growth-engine/terms/): USD 5,000-60,000 credits, 12-month validity and eligibility limits.
  - [Create your Azure free account or pay as you go](https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account): $200 for 30 days, 65+ always-free services, sign-up requirements and the $1 hold.
  - [Azure for Students](https://azure.microsoft.com/en-us/free/students): The student $100 offer and the Azure for Startups $1,000-5,000 card.
  - [Microsoft for Startups](https://www.microsoft.com/en-us/startups): Up to $150,000 in Startup credits and how they unlock.
  - [AWS Free Tier FAQs](https://aws.amazon.com/free/free-tier-faqs/): The $200 credits, 6-month term, 30+ Always Free services and payment method rules.
  - [AWS Activate Credits](https://aws.amazon.com/startups/credits): Founders, Portfolio and AI startup tiers and who can apply.
  - [AWS Startups FAQ](https://startups.aws.com/faq): Reapplying, Org IDs, credit expiry and transfer rules.
---
四家大云的「免费」其实是三种东西：不过期的永久免费额度、新账号才有的试用额度、要以公司身份申请的初创额度。三者门槛和期限差别很大，混在一起看容易误会。

## 先说结论：先分清是哪一种免费

- **永久免费**：按官方列出的数字，Oracle Always Free 的存储与出站流量最多；Google Cloud 是 1 台 e2-micro，只能开在 3 个美国区域；Azure 与 AWS 的永久免费以按月限额的托管服务为主，且都要转成付费账户才能长期保留。见「第一步」。
- **新客试用**：Google Cloud $300/90 天、Oracle $300/30 天、Azure $200/30 天、AWS 最高 $200/6 个月；在校大学生另有 Azure for Students $100（免信用卡）。见「第二步」。
- **初创额度**：AWS Activate、Google for Startups Cloud Program、Microsoft for Startups 都在官网开放申请；原 Oracle for Startups 页面已跳转，Oracle 新的 Startup Growth Engine 只在 Oracle 指定的国家受理。见「第三步」。

## 第一步：永久免费，不过期但都有条件

点平台名进站内详情页；限额按月重置，不结转。

「开户要求」一项只写官方页面写明的内容。

- **[Oracle Cloud Always Free](/d/oracle-always-free/)**：永久免费内容：AMD 与 Arm 计算实例、200GB 块存储、10GB 对象存储、2 个 20GB 自治数据库、每月 10TB 出站；限制：受容量限制，可能开不出实例；闲置 30 天以上的账号可能被停用；开户要求：信用卡或可当信用卡用的借记卡验证，不收 PIN 借记卡、虚拟卡与预付卡；每人限一个免费账号
- **[Google Cloud Free Tier](/d/gcp-always-free-e2-micro/)**：永久免费内容：1 台 e2-micro、30GB 标准永久磁盘、每月 1GB 北美出站，另有 20+ 项每月免费额度；限制：e2-micro 只能开在 us-west1、us-central1、us-east1；出站不含中国、澳大利亚目的地；开户要求：需有效账单账户，开户绑信用卡或其他付款方式，有 $0–1 临时授权
- **[Azure 永久免费服务](/d/azure-free-account-200/)**：永久免费内容：65+ 项服务按月免费（如 Functions 每月 100 万次请求、Cosmos DB 1,000 RU/s 与 25GB）；新客另有 12 个月免费额度；限制：免费账号 30 天内或额度用完须转按量付费，才能继续享受免费服务；开户要求：手机号、非预付信用卡或借记卡、Microsoft 或 GitHub 账号，可能有 $1 临时授权
- **[AWS Always Free](/d/aws-free-tier-200-credits/)**：永久免费内容：30+ 项服务按月限额免费，Free plan 与 Paid plan 都有；限制：Free plan 账号 6 个月或额度用完即关闭，要长期用须升级 Paid plan；开户要求：多数新客注册不需付款方式，个别会被要求补充付款方式验证身份

应用托管：下面三家部署代码或网站，不是 VPS，不在上面四家之列，单独列出。

- [Railway 免费计划](/d/railway-free-plan/)：每月 $5 用量，每服务最高 1 vCPU / 0.5 GB 内存，免绑卡；5–10 分钟无出站流量即休眠。
- [Fly.io 免费计划](/d/flyio-free-plan/)：最多 3 台 Machine，绑卡后每月 $5 用量；当月超过 $5，整月用量按标准价计费。
- [alwaysdata 免费档](/d/alwaysdata-free-plan-for-life/)：0 €/月、终身：1 GB SSD、256 MB 内存、¼ CPU，限个人用途，共享托管。
- [alwaysdata 终身免费托管：1GB/256MB](/guides/alwaysdata-free-plan/)：能做什么、个人用途规则、注册与备份 →

## 第二步：新客试用的额度与期限

试用额度到期作废，不用完也不退。

按有效期从长到短排；学生版单列一行。

- **[AWS Free Tier](/d/aws-free-tier-200-credits/)**：试用额度：最高 $200（注册得 $100，试用基础服务再得最多 $100），6 个月；限制：6 个月或额度用完账号自动关闭；不升级 Paid plan 不会扣费；Free plan 不能领 Activate 等其他推广额度；开户要求：多数新客不需付款方式
- **[Google Cloud 免费试用](/d/gcp-300-credit/)**：试用额度：$300，90 天；限制：从未付费使用过 Google Cloud、Maps、Firebase；2026-11-16 起开户的 $300 不能用于 Gemini 平台（原 Vertex AI）；开户要求：绑信用卡或其他付款方式，部分国家需验证银行账户
- **[Oracle Cloud 免费试用](/d/oracle-cloud-300-trial-30d/)**：试用额度：US$300，30 天；限制：$300 只在部分国家发放；30 天后不升级，账号保留 Always Free；开户要求：同上：信用卡或可当信用卡用的借记卡，每人一个免费账号
- **[Azure 免费账号](/d/azure-free-account-200/)**：试用额度：$200，30 天；限制：不能用于 Marketplace；30 天内或额度用完须转按量付费，否则账号停用；每位新客限一个；开户要求：手机号、非预付卡、Microsoft 或 GitHub 账号
- **[Azure for Students](/d/azure-for-students-100/)**：试用额度：$100，12 个月内用；限制：仅全日制大学生，每人一个；在读期间每年可续；额度用完不转付费则停用；开户要求：学校邮箱注册，免信用卡

## 第三步：初创额度要以公司身份申请

四家都要审核，金额以批复为准；个人项目一般不符合。

「现状」一项是 2026-12-05 官网能看到的情况。

- **[AWS Activate](/d/aws-activate-credits/)**：额度：Founders 起步 $1,000、最高 $5,000；Portfolio 最高 $200,000；之后另有邀请制 AI 初创额度；门槛：B 轮前、成立 10 年内；Portfolio 需 Activate Provider 的 Org ID；AWS 账号须在 Paid Tier；再申请只补差额；现状：开放申请，官方称 5–10 个工作日答复
- **Google for Startups Cloud Program**：额度：Start 档 $2,000；融资档（Scale、Scale AI）$200,000–$350,000，分两年发；门槛：Start：成立 2 年内、有可用 MVP；融资档：可核实的 Pre-Seed 至 A 轮融资；需与官网同域名的企业邮箱和账单账户 ID；现状：开放申请，官方称多数 5–7 天答复
- **Microsoft for Startups**：额度：企业验证后最多 $5,000，随 Azure 持续用量逐步解锁，累计最高 $150,000；另有 Azure for Startups 新客免申请先得 $1,000；门槛：面向开发软件产品的早期初创，已在用其他云也可申请；Azure for Startups 额度 90 天有效（验证后 180 天），需信用卡验证身份；现状：开放申请
- **Oracle Startup Growth Engine**：额度：入选公司获 USD 5,000–60,000 OCI 额度，12 个月有效；门槛：仅限 Oracle 指定的国家/地区；须为合法注册的科技公司，并接受尽职调查；现状：原 Oracle for Startups 页面已跳转到 OCI 首页；开放国家清单待核实

## 常见问题

- **四家云都有永久免费吗？**：都有，但内容不同：Oracle Always Free 的存储与出站最多，Google Cloud 给 1 台 e2-micro、只能在 3 个美国区，Azure 与 AWS 的永久免费以按月限额的托管服务为主，都要转成付费账户才能长期保留。
- **新客试用额度各是多少？**：Google Cloud $300/90 天、Oracle $300/30 天、Azure $200/30 天、AWS 最高 $200/6 个月；在校学生另有 Azure for Students $100，不用信用卡。
- **初创额度谁都能申请吗？**：不是。AWS Activate、Google for Startups、Microsoft for Startups 都在官网开放申请，但多要公司身份或合作方推荐；原 Oracle for Startups 页面已跳转，新的 Startup Growth Engine 只在指定国家受理。

## 提醒与待核实

- **绑卡是验证，不是扣款**：Google 会有 $0–1 临时授权，Azure 可能有 $1 临时授权，Oracle 会不定期做临时授权（通常 3–5 天释放）；Oracle 不收虚拟卡、预付卡和需 PIN 的借记卡。AWS 多数新客不需要付款方式。
- **永久免费也要账号一直有效**：Google Cloud 的免费额度要账单账户有效，试用结束不升级付费账户，资源会停止并在 30 天宽限期后删除；Azure 免费账号与 AWS Free plan 到期都要转成付费账户才能继续用。
- **一人一号**：Oracle 每人只许一个免费账号，Azure 每位新客限一个免费账号，Google 的 $300 每位客户限一次。
- **超出就按标准价计费**：转成付费账户后，超出免费限额的部分照常扣费；选错区域或机型也不算免费。
- **初创额度不是每年白领**：AWS Activate 再次申请须高于已获批金额、只补差额且有终身上限；Google 说明资格每年调整，往年入选不保证再入选；Oracle Growth Engine 额度 12 个月到期。

- [2026 年真正免费的 VPS：只剩 Oracle 和 Google Cloud 两家](/guides/free-vps-2026/)：只讲能开机器的那部分：额度、抢机、验卡与扣费。

## 来源与参考

- [Free Google Cloud features and trial offer](https://docs.cloud.google.com/free/docs/free-cloud-features)：$300/90 天试用、Free Tier 各产品月限额与 e2-micro 区域。
- [Google for Startups Cloud Program](https://cloud.google.com/startup)：Start 与融资档额度、申请所需材料与常见问题。
- [Oracle Cloud Free Tier](https://www.oracle.com/cloud/free/)：$300/30 天试用、Always Free 服务清单、卡种与一人一号规则。
- [Oracle Startup Growth Engine terms and conditions](https://www.oracle.com/uk/artificial-intelligence/startup-growth-engine/terms/)：USD 5,000–60,000 额度、12 个月有效与资格限制。
- [Create your Azure free account or pay as you go](https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account)：$200/30 天、65+ 项永久免费服务、注册所需材料与 $1 临时授权。
- [Azure for Students](https://azure.microsoft.com/en-us/free/students)：学生版 $100 与 Azure for Startups $1,000–5,000 两张卡片。
- [Microsoft for Startups](https://www.microsoft.com/en-us/startups)：最高 $150,000 Startup credits 与逐步解锁方式。
- [AWS Free Tier FAQs](https://aws.amazon.com/free/free-tier-faqs/)：$200 额度、6 个月期限、30+ 项 Always Free 与付款方式要求。
- [AWS Activate Credits](https://aws.amazon.com/startups/credits)：Founders、Portfolio 与 AI 初创三档额度和申请门槛。
- [AWS Startups FAQ](https://startups.aws.com/faq)：再次申请、Org ID、额度到期与不可转让等规则。
