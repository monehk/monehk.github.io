---
title: "2026 免费 VPS：只剩 Oracle 与 Google Cloud"
url: free-vps-2026
description: "真正不过期的免费 VPS 只剩 Oracle Always Free 与 Google Cloud e2-micro（1GB、美国）；AWS、Azure 已改成限时额度。"
category: cloud
date: 2026-12-06
verified: 2026-12-06
draft: false
title_en: "Free VPS in 2026: Only Oracle and Google Cloud"
description_en: "In December 2026 only Oracle Always Free and Google Cloud's e2-micro give a free VPS with no end date. AWS and Azure credits expire; unknown hosts bill later."
answer_en: "Only two free VPS options have no end date in December 2026: Oracle Always Free and Google Cloud's e2-micro, while AWS and Azure give credits that expire. Oracle's A1 allowance is now 1,500 OCPU hours and 9,000 GB hours a month — 2 OCPUs and 12 GB for a free tenancy — and an instance left idle for 7 days can be reclaimed. New AWS accounts opened from 15 July 2025 get $100 plus up to $100 for tasks within 6 months, and a public IPv4 adds about $3.60 a month at both AWS and Google. Checked 6 December 2026."
body_en: |
  The short version: as of December 2026, only Oracle Cloud Always Free and Google Cloud's e2-micro give you a VPS that keeps running with no end date. AWS and Azure hand out credit that lasts a few months and then stops the machine. Every figure below was re-checked against the official pages on 6 December 2026, and the parts of older guides that no longer match are called out.

  ## The short answer: only two never expire

  - **Only two are permanent**: Oracle Always Free and Google Cloud's e2-micro. AWS and Azure give credits that expire. See Step 1.
  - **Oracle's A1 is no longer 4 cores and 24 GB**: the official page now says 1,500 OCPU hours and 9,000 GB hours a month, which is 2 OCPUs and 12 GB for a free tenancy. Leave it idle for 7 days and it may be reclaimed. See Step 2.
  - **New AWS accounts no longer get 12 months**: since 15 July 2025 it is $100 plus up to $100 for tasks, 6 months at most. Accounts opened before that date keep the old rules. See Step 4.
  - **The bill hides in the extras**: a public IPv4 costs $0.005 an hour (about $3.60 a month) at both AWS and Google, and Google's free allowance covers one hour a month. See Steps 3 and 4.

  ## Step 1: what each cloud's "free" actually is

  "Free" at these clouds means two different things: an allowance with no end date, small but always on, or credit handed out at sign-up that runs out. Comparing them as if they were the same is how people end up disappointed.

  - **Oracle Cloud Always Free**: two 1 GB AMD micro machines plus Arm capacity equal to 2 cores and 12 GB, 200 GB of block storage, 20 GB of object storage and 10 TB of outbound traffic a month, with no end date.
  - **Google Cloud Free Tier**: one e2-micro (2 shared vCPUs, 1 GB of memory) with a 30 GB standard disk, in three US regions only, with no end date.
  - **AWS**: $100 for a new account plus $100 more for five starter tasks, 6 months at most. When it ends, the account closes itself.
  - **Azure**: $200 to spend in 30 days. Move to pay-as-you-go and you keep 750 hours of a B1s machine a month for 12 months.

  ## Step 2: Oracle, what it gives and what it costs

  If you want one machine to keep running something, Oracle is still the first choice, but the free allowance only applies in the region you pick at sign-up.

  - **Allowance**: two E2.1.Micro machines with 1 GB of memory each. Arm A1 gets 1,500 OCPU hours and 9,000 GB hours a month, which is 2 OCPUs and 12 GB for a free tenancy, plus 200 GB of block storage, 20 GB of object storage and 10 TB of outbound traffic a month.
  - **Region**: free resources only count in the home region. Anything in another region is billed at normal rates, so a wrong choice at sign-up means a new account or a bill.
  - **Capacity**: A1 is often out of stock, and an "out of host capacity" error just means no room. Oracle's advice is to try another availability domain or wait. The instance-grabbing scripts floating around are not in the official docs, so do not bet the account on them.
  - **Staying alive**: Oracle calls an instance idle when CPU at the 95th percentile, network and memory are all below 20% over 7 days, and may reclaim it. A machine doing real work rarely qualifies; one that was set up and forgotten often does. The "keep-alive scripts" people share are folklore: the official test is utilisation.
  - **Card check**: credit cards and debit cards that work like credit cards only. Cards with a PIN, virtual cards, single-use cards and prepaid cards are refused. Oracle also runs small authorisation holds now and then, usually released in 3 to 5 days.
  - **Going over**: if the A1 total is above 2 OCPUs and 12 GB when the trial ends, every A1 instance is disabled and deleted after 30 days unless the account is upgraded to paid.
  - **One account**: one free account per person. The sign-up FAQ says an account idle for 30 days may be treated as abandoned; the help docs say it stays active if used within 60 days. Plan for 30.

  ## Step 3: Google Cloud's 1 GB machine

  Google's free machine is small, but the rules are simple. It suits a small service, a bot or a relay.

  - **Machine**: one e2-micro, 2 shared vCPUs totalling 0.25 of a core and 1 GB of memory. The limit is by hours per month across all e2-micro instances, not by instance count.
  - **Region**: us-west1 (Oregon), us-central1 (Iowa) and us-east1 (South Carolina) only. Visitors in Asia reach it over a Pacific route.
  - **Outbound**: 1 GB a month from North America to anywhere except China and Australia. Beyond that it is billed at standard rates. Hong Kong and Japan are not excluded, so the older claim of "not China, Hong Kong or Japan" is wrong.
  - **IP charge**: a public IPv4 in use costs $0.005 an hour, about $3.60 a month, and the free allowance is one hour a month. The machine is free, the address is not, and this is the easiest line to miss.
  - **Card check**: a billing account is required with a credit card or another payment method, and sign-up places a $0 to $1 hold. Some countries also require bank account verification.
  - **Going over**: when the $300 trial for 90 days ends without an upgrade, resources are stopped and deleted after a 30-day grace period. Google also reserves the right to change the free tier with 30 days' notice.

  ## Step 4: AWS and Azure, credits that expire

  Both are time-limited now. When the credit runs out or the period ends, the machine stops, and keeping the data means moving to paid.

  - **AWS credit**: $100 at sign-up, plus $20 for each of the five starter tasks: EC2, RDS, Lambda, Bedrock and Budgets. $200 at most.
  - **AWS deadline**: the Free plan lasts 6 months or until the credit runs out, whichever comes first. The account is then suspended, the data kept for 90 days, then erased.
  - **AWS older accounts**: accounts opened before 15 July 2025 keep the legacy rules, with 12-month trials and the 30+ always-free services.
  - **AWS card check**: most new accounts need no payment method; some are asked for one to verify identity.
  - **AWS IP charge**: a public IPv4 is $0.005 an hour, idle Elastic IPs included, about $3.60 a month for one address.
  - **AWS guardrails**: on the Paid plan you can set a monthly spend limit from $20, with alerts at 50, 75 and 90 percent and a pause at the limit.
  - **Azure credit**: $200 to use within 30 days, and the card is not charged while the account is a free account.
  - **Azure 12 months**: after moving to pay-as-you-go, 750 hours a month each of B1s, B2pts v2 (Arm) and B2ats v2 (AMD), plus 65+ services that are always free.
  - **Azure deadline**: move to pay-as-you-go within 30 days or when the credit runs out, or the account and its services are disabled.
  - **Azure card check**: a phone number, a non-prepaid credit or debit card, and a Microsoft or GitHub account. A $1 hold is placed. Hong Kong and Brazil accept credit cards only.
  - **Azure overage**: once on pay-as-you-go, anything above the monthly free amounts is billed, including 12-month services that keep running after the year.

  ## "Free VPS" from unknown hosts: the bill arrives later

  Search for a free VPS and most results are this kind: no card, no verification, set up in a minute. The cost comes later.

  - **The IP may be burnt**: shared and recycled addresses often sit on spam lists, so mail, sign-ups and verification codes get blocked.
  - **The host can read your files**: root belongs to someone else, and keys, databases and logs are within reach.
  - **It can vanish**: no contract, no export, and the shutdown arrives by one email, if at all.
  - **Keep nothing you cannot lose**: fine as a sandbox, but keep your own copy of anything important.

  ## When free is not enough

  The simplest fix is a small VPS at $3 to $5 a month: its own IPv4, no reclaiming because it sat idle, and the data stays in your hands. On a tighter budget, the cloud section of this site always has $10 to $20 a year machines; before buying, check the renewal price and where the server sits.

  ## FAQ

  - **Is there a free VPS without a credit card?**: Not at the big clouds: Oracle, Google and Azure all verify a card. Only AWS skips the payment method for most new accounts, may still ask for one, and gives 6 months. Anything advertised as no card and no verification is an unknown host.
  - **Which is best value in 2026?**: On paper, Oracle: 2 OCPUs and 12 GB, 200 GB of storage, 10 TB of outbound. The price is a fixed region, A1 stockouts and a possible reclaim after 7 idle days. For one small 1 GB service, Google is simpler, but budget about $3.60 a month for the public IPv4.
  - **Do Minecraft servers and bots fit?**: A Telegram or Discord bot fits on Google's 1 GB. A Minecraft server wants 4 GB or more, so only Oracle's A1 is enough, if you can get the capacity and keep it busy.
  - **How does idle reclaim and keep-alive work?**: Oracle only calls it idle when CPU at the 95th percentile, network and memory are all under 20% over 7 days. There is no official keep-alive script; serving real traffic is enough. Google has no such rule, but a stopped machine that keeps a static IP is still billed at $0.005 an hour.
  - **What happens when the free traffic runs out?**: Google bills usage above the free limits at standard rates. AWS draws on the credits, then requires an upgrade to the Paid plan. Oracle's free account cannot provision beyond its allowance, and billing starts after an upgrade. The lines that appear out of nowhere are Google's IP charge and small outbound amounts.

  ## Related entries

  - [Oracle Cloud always free: 2 Arm cores and 200 GB](/d/oracle-always-free/): two 1 GB AMD machines plus Arm capacity equal to 2 cores and 12 GB, 200 GB of storage and 10 TB of traffic.
  - [Google Cloud always free: one e2-micro and a 30 GB disk](/d/gcp-always-free-e2-micro/): the free machine and its three US regions.
  - [AWS Free Tier: up to $200 for new accounts](/d/aws-free-tier-200-credits/): credits, the 6-month limit and what happens afterwards.
  - [Azure free account: $200 for 30 days and 12 months of free VMs](/d/azure-free-account-200/): the credit, the B1s hours and the switch to pay-as-you-go.

  ## Sources

  - [Oracle Cloud Free Tier](https://www.oracle.com/cloud/free/): the $300 trial, accepted cards and one account per person.
  - [Always Free Resources](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm): every free allowance, the idle test and the capacity error.
  - [Oracle Cloud Infrastructure Free Tier](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier.htm): what happens to an oversized A1 footprint after the trial.
  - [What happens when the promotion expires](https://docs.oracle.com/en-us/iaas/Content/GSG/Tasks/signingup_topic-What_Happens_When_the_Promotion_Expires.htm): how long a free account stays active.
  - [Google Cloud Free Tier](https://cloud.google.com/free/docs/free-cloud-features): the e2-micro regions, the 30 GB disk and the 1 GB of outbound traffic.
  - [Compute Engine machine types](https://docs.cloud.google.com/compute/docs/general-purpose-machines): what an e2-micro actually is.
  - [VPC network pricing](https://cloud.google.com/vpc/network-pricing): external IPv4 at $0.005 an hour and the one free hour a month.
  - [AWS Free Tier](https://aws.amazon.com/free/): $100 plus $100 for tasks, and the 6-month Free plan.
  - [AWS Free Tier FAQs](https://aws.amazon.com/free/free-tier-faqs/): suspension, the 90-day data window and spend limits.
  - [AWS Free Tier update announcement](https://aws.amazon.com/blogs/aws/aws-free-tier-update-new-customers-can-get-started-and-explore-aws-with-up-to-200-in-credits/): the 15 July 2025 cut-off and the legacy exception.
  - [Amazon VPC pricing](https://aws.amazon.com/vpc/pricing/): public IPv4 at $0.005 an hour, idle addresses included.
  - [Create your Azure free account](https://azure.microsoft.com/en-us/free/): the $200 credit, the $1 hold and accepted cards.
  - [Explore free Azure services](https://azure.microsoft.com/en-us/pricing/free-services/): the 12-month and always-free service lists.
---
结论先说：到 2026 年 12 月，不过期、能一直跑的免费 VPS 只有两台——Oracle Cloud Always Free 和 Google Cloud 的 e2-micro。AWS 和 Azure 给的是几个月内有效的额度，到期停机。下面每个数字都对着官方页面重核过（2026-12-06），旧教程里过时的部分直接标出来。

## 先说结论：真正不过期的只有两家

- **不过期的只有两家**：Oracle Always Free 和 Google Cloud e2-micro；AWS、Azure 都是限时额度。见「第一步」。
- **Oracle 的 A1 已经不是 4 核 24GB**：官方现在写每月 1,500 OCPU 小时 + 9,000 GB 小时，免费账号折合 2 OCPU + 12GB；7 天一直闲着可能被回收。见「第二步」。
- **AWS 新号没有 12 个月免费层了**：2025-07-15 起改成 $100 + 最多 $100 任务奖励，Free plan 最长 6 个月；之前注册的老号规则不变。见「第四步」。
- **账单坑多在配套**：AWS 和 GCP 的公网 IPv4 都是 $0.005/小时（约 $3.6/月），GCP 的免费额度只覆盖每月 1 小时。见「第三步」「第四步」。

## 第一步：先看四家的「免费」各是什么

四家的「免费」其实是两种东西：一种是不过期的免费档，机器小但一直在；一种是注册就送的额度，花完或到期就停。混在一起比，容易得出错误结论。

- **Oracle Cloud Always Free**：2 台 1GB 的 AMD 小机 + 折合 2 核 12GB 的 Arm 机，200GB 块存储、20GB 对象存储、每月 10TB 出站，不过期。
- **Google Cloud Free Tier**：1 台 e2-micro（2 个共享 vCPU、1GB 内存）+ 30GB 标准盘，只能开在美国三个区，不过期。
- **AWS**：新号 $100，做完 5 个入门任务再拿 $100，最长 6 个月；到期账号自动关闭。
- **Azure**：$200 用 30 天；转成按量付费后，12 个月内每月 750 小时 B1s。

## 第二步：Oracle 能给你什么、代价是什么

想要一台能长期跑东西的机器，Oracle 仍是首选，但免费额度只认注册时选的那个区域。

- **额度**：AMD 的 E2.1.Micro 两台，各 1GB 内存；Arm 的 A1 每月 1,500 OCPU 小时 + 9,000 GB 小时，免费账号折合 2 OCPU + 12GB；块存储 200GB、对象存储 20GB、出站 10TB/月。
- **区域**：免费资源只在 home region 生效，开在别的区域照价收费；注册时选错，之后要么换号，要么认账。
- **抢机**：A1 常年缺货，报 Out of host capacity 就是没容量，官方只说换个可用域或过会儿再试。社区的抢机脚本不在官方说明里，别把账号押在上面。
- **保活**：7 天里 CPU 95 分位、网络、内存三项都低于 20% 才判闲置，可能被回收；真跑着服务一般碰不到，开了不用最容易中。网上流传的「保活脚本」是民间说法，官方只看利用率。
- **验卡**：只收信用卡和能当信用卡用的借记卡，不收需 PIN 的借记卡、虚拟卡、一次性卡和预付卡；会不定期做小额预授权，通常 3–5 天释放。
- **超量**：试用结束时 A1 总量超过 2 OCPU / 12GB，所有 A1 实例会被停用、30 天后删除，除非升级付费账号。
- **账号**：一人一个免费号；注册页 FAQ 说 30 天不活动可能被当成弃用，帮助文档说 60 天内用过就有效，保守按 30 天算。

## 第三步：Google Cloud 的 1GB 机器

Google 的免费机器小，规则反而简单，适合挂个小服务、机器人或中继。

- **机器**：1 台 e2-micro，2 个共享 vCPU（合计 0.25 核）+ 1GB 内存；按月累计小时数算，不是按台数。
- **区域**：只有 us-west1（俄勒冈）、us-central1（爱荷华）、us-east1（南卡）三个美国区，亚洲访问走太平洋线路。
- **出站**：每月 1GB 从北美出到全球，不含中国和澳大利亚；超了按标准价。香港、日本不在排除名单——旧文写成「不含中国/香港/日本」是错的。
- **IP 费**：公网 IPv4 在用就 $0.005/小时，约 $3.6/月，免费额度只有每月 1 小时。机器免费、IP 不免费，这是最容易漏的一笔。
- **验卡**：必须有账单账户，绑信用卡或其他付款方式，开户有 $0–1 的预授权；部分国家还要验证银行账户。
- **超量**：$300/90 天的试用到期不升级，资源会被停、30 天宽限期后删除；免费档本身 Google 也写明可提前 30 天通知调整。

## 第四步：AWS 与 Azure 的限时额度

这两家现在都算「限时免费」：额度用完或到期，机器就停，想留数据得升级付费。

- **AWS 额度**：新号 $100，完成 EC2、RDS、Lambda、Bedrock、Budgets 五个任务各加 $20，最多 $200。
- **AWS 期限**：Free plan 最长 6 个月或额度用完，先到为准；到期账号被停，数据留 90 天，之后永久删除。
- **AWS 老号**：2025-07-15 前注册的仍是旧规则，12 个月试用 + 30 多项 always free，不受影响。
- **AWS 验卡**：多数新号注册不用付款方式，个别会被要求补卡验证身份。
- **AWS IP 费**：公网 IPv4 $0.005/小时，闲置的弹性 IP 一样收，一个地址约 $3.6/月。
- **AWS 防扣费**：升级 Paid plan 后可以设 $20 起的花费上限，50%/75%/90% 提醒，到顶自动暂停项目。
- **Azure 额度**：$200，30 天内用完；免费账号期间不扣卡。
- **Azure 12 个月**：转按量付费后每月 750 小时 B1s，另有 B2pts v2（Arm）、B2ats v2（AMD）各 750 小时，65+ 项服务永久免费。
- **Azure 期限**：30 天或额度用完必须转按量付费，否则账号和服务一起被停。
- **Azure 验卡**：手机号 + 非预付信用卡或借记卡 + 微软/GitHub 账号，$1 预授权；香港和巴西只收信用卡。
- **Azure 超量**：转按量后超出每月免费量照价；12 个月到期的服务继续跑，就按量计费。

## 「野鸡免费 VPS」：省下的钱在后面

搜「永久免费 VPS」，排在前面的多是这类：不用卡、不用验证、说给就给。真拿去跑东西，代价在后面。

- **IP 可能早被拉黑**：共享和回收的 IP 常在垃圾邮件名单里，发信、注册、收验证码都可能被拦。
- **运营方能看你的文件**：root 在别人手里，密钥、数据库、聊天记录都可能被翻。
- **说关就关**：没有合同、没有导出，跑路或清退只发一封邮件，甚至不发。
- **别放丢不起的东西**：当试验田可以，重要数据自己留一份。

## 免费不够用的时候

最省事的做法是换一台 3–5 美元/月的小 VPS：有独立 IPv4、不会因为闲置被收、数据在自己手里。真要压预算，本站云分类里常年有 $10–20/年的低价机，买之前先看续费价和机房位置。

## 常见问题

- **不用信用卡的免费 VPS？**：大厂里基本没有：Oracle、Google、Azure 都要验卡，只有 AWS 多数新号注册不用付款方式，但可能被要求补卡，而且只给 6 个月。说「不用卡、不用验证」就能给的，基本是野鸡站。
- **2026 年最值的一家？**：只看规格是 Oracle：折合 2 OCPU + 12GB 内存、200GB 存储、10TB 出站。代价是区域固定、A1 缺货、7 天闲置可能被回收。只挂个 1GB 小服务，GCP 更省心，但记得算上约 $3.6/月的公网 IPv4。
- **Minecraft 服与挂机能跑吗？**：挂 Telegram、Discord 机器人，GCP 的 1GB 机器够用。开 Minecraft 服一般要 4GB 以上，只有 Oracle 的 A1 撑得住，前提是抢到容量、别让它闲下来。
- **闲置回收与保活怎么做？**：Oracle 只在 7 天里 CPU 95 分位、网络、内存三项都低于 20% 时才判闲置；官方没有「保活脚本」，正常提供服务就不会中。GCP 没有这条，但停机的机器如果还挂着静态 IP，照样按 $0.005/小时收。
- **免费流量用完以后？**：GCP 写明超出免费额度按标准价计费；AWS 先扣额度，扣完必须升级 Paid plan；Oracle 免费账号开不出超过额度的资源，升级付费后才按量收。真正容易突然冒出来的，是 GCP 的 IP 费和小额出站。

## 站内相关条目

- [Oracle Cloud 永久免费：2 台 AMD 小机 + 2 核 12GB Arm 机](/d/oracle-always-free/)：200GB 块存储、每月 10TB 出站，不过期。
- [Google Cloud 永久免费：1 台 e2-micro + 30GB 标准盘](/d/gcp-always-free-e2-micro/)：免费机器的规格与三个美国区。
- [AWS Free Tier：新客最高 $200 额度](/d/aws-free-tier-200-credits/)：额度构成、6 个月期限与到期后的处理。
- [Azure 免费账号：$200 额度 30 天 + 12 个月免费虚拟机](/d/azure-free-account-200/)：额度、B1s 小时与转按量付费的条件。

## 来源与参考

- [Oracle Cloud Free Tier](https://www.oracle.com/cloud/free/)：$300 试用、卡种与一人一号规则。
- [Always Free Resources](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm)：免费额度明细、闲置回收判定与容量报错说明。
- [Oracle Cloud Infrastructure Free Tier](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier.htm)：试用结束后 A1 超量怎么处理。
- [What happens when the promotion expires](https://docs.oracle.com/en-us/iaas/Content/GSG/Tasks/signingup_topic-What_Happens_When_the_Promotion_Expires.htm)：免费账号的有效期说明。
- [Google Cloud Free Tier](https://cloud.google.com/free/docs/free-cloud-features)：e2-micro 区域、30GB 盘与 1GB 出站。
- [Compute Engine 机器类型](https://docs.cloud.google.com/compute/docs/general-purpose-machines)：e2-micro 的 vCPU 与内存。
- [VPC network pricing](https://cloud.google.com/vpc/network-pricing)：外网 IPv4 $0.005/小时与每月 1 小时免费。
- [AWS Free Tier](https://aws.amazon.com/free/)：$100 + $100 任务奖励、Free plan 6 个月。
- [AWS Free Tier FAQs](https://aws.amazon.com/free/free-tier-faqs/)：停号、数据保留 90 天与花费上限。
- [AWS Free Tier 更新公告](https://aws.amazon.com/blogs/aws/aws-free-tier-update-new-customers-can-get-started-and-explore-aws-with-up-to-200-in-credits/)：2025-07-15 起的新规则与老号例外。
- [Amazon VPC pricing](https://aws.amazon.com/vpc/pricing/)：公网 IPv4 $0.005/小时，闲置地址也收。
- [Create your Azure free account](https://azure.microsoft.com/en-us/free/)：$200/30 天、$1 预授权与卡种。
- [Explore free Azure services](https://azure.microsoft.com/en-us/pricing/free-services/)：12 个月与永久免费的服务清单。
