---
title: '[全球]AWS Free Tier新客最高$200额度：Google/GitHub登入，多数免绑卡（6个月）'
url: aws-free-tier-200-credits
category: cloud
link: https://aws.amazon.com/start-here/
domain: aws.amazon.com
brand: Amazon Web Services
value: 最高 $200（$100 立得 + $100 做任务）
value_num: 200
cost: 真正免费
value_tier: high
utility: false
backlogged: false
highlight: 新版注册用 Google／GitHub／Apple／Amazon 账号直接登，多数新客免信用卡；立得 $100，再试用 EC2、RDS、Lambda、Bedrock、Budgets 等基础服务补满 $100，额度 6 个月或用完即止
regions: '[全球] AWS 新版注册（Sign up for AWS）；仅限从未有过 AWS 账号的新客'
kyc_level: none
start: '2026-09-16'
end: ''
conditions: 多数新客户注册免卡，可能随机要求 $1 预授权验证（3–5 天释放）；只对全新客户，有 AWS 账号历史的进 Paid plan 并要绑卡；新版入口分批推送，部分账号看不到；第二笔$100需在控制台任务页完成试用；Free plan只能访问部分服务；额度6个月不延长，到期90天内不升级就删档；公网IPv4与超额用量从额度扣。EC2用密钥对SSH、安全组自行放行端口（默认22）；Lightsail一键SSH、套餐自带公网IPv4，静态IP挂机免费、闲置超1小时$0.005/小时。
steps:
- 打开 aws.amazon.com/start-here，点 Create account，选 Google／GitHub／Apple／Amazon 登录
- 填姓名、地址、电话并验证邮箱，多数情况不用填卡
- 进控制台看 Free Tier 任务页，按提示跑一遍 EC2、RDS、Lambda、Bedrock、Budgets 拿第二笔 $100
- 要用编码智能体就把控制台给的 MCP 提示词粘进 Kiro／Claude Code／Cursor
- 免费期结束前把资源删掉，避免升级付费后计费
risk: '新版注册还在灰度，免卡入口不是人人都看得到；被要求补卡时有 $1 预授权；Free plan 只覆盖指定服务，超额或升级照常计费；6 个月后账号自动关闭，忘备份就丢数据。'
source_url: https://aws.amazon.com/blogs/aws/aws-reimagines-the-getting-started-experience/
source: AWS 官方 Free Tier 页与 Free Tier FAQ（2026-11-23 实读：$100+$100、6 个月、30+ Always Free、Free plan 限部分服务、到期 90 天删档）+ AWS News Blog 公告（2026-09-16）+ AWS 文档 Sign up for AWS (new) + Lightsail 计费 FAQ（2026-11-23：短期免费试用已取消，改由 Free Tier 额度抵扣；静态 IPv4 闲置 $0.005/小时）+ The Proof Desk 复核（2026-10-09：公网 IPv4 $0.005/小时）
last_verified: '2026-11-23'
verified: true
draft: false
title_en: '[Global] AWS Free Tier: up to $200 in credits for new customers, Google/GitHub sign-in, no card for most (6 months)'
value_en: Up to $200 ($100 at sign-up + $100 for tasks)
highlight_en: 'The new sign-up takes Google, GitHub, Apple or Amazon logins and most new customers need no card: $100 at once, up to $100 more for trying EC2, RDS, Lambda, Bedrock and Budgets, for 6 months or until the credits run out'
regions_en: '[Global] AWS Sign up for AWS (new); new customers only, no previous AWS account'
conditions_en: New customers only, with prior AWS accounts moved to Paid and a card; most need no card but may face a $1 authorisation released in 3-5 days; the new signup rolls out gradually; the second $100 needs the console tasks; Free reaches only some services; the six months do not extend and deletion follows 90 days after expiry; IPv4 and overage come out of credit. EC2 uses key-pair SSH with security groups you open (22 by default); Lightsail has one-click SSH and its own public IPv4, free on a static IP while running and $0.005 an hour once idle over an hour.
risk_en: 'The new sign-up is still rolling out, so the no-card entry is not shown to everyone; when a card is demanded it takes a $1 pre-authorisation; the free plan covers only listed services, with billing normal past the allowance or after upgrading; after six months the account closes.'
body_en: 'The 2026 Free Tier splits Free and Paid plans: new customers start Free with $100 of credit and earn up to $100 more by trying basics from the console tasks (EC2, Bedrock playground, cost budget, Lambda, RDS), $200 in all within six months or until spent. Free opens a subset of 90+ services (EC2, S3, RDS, Aurora, DynamoDB, Bedrock and more) with 30+ Always Free items at monthly limits, but not every service and no other promotions such as Activate. At expiry or exhaustion the account closes, keeps data 90 days for recovery by upgrading, then deletes it. The console offers an MCP prompt for Kiro, Claude Code or Cursor. Watch public IPv4 at $0.005 an hour since 1 February 2024 (about $3.65 a month each, taken from credit first) and Lightsail''s old three-month trial, now covered by Free Tier credit.'
steps_en:
- Open aws.amazon.com/start-here, choose Create account and sign in with Google, GitHub, Apple or Amazon
- Enter your details and verify the email; most people are not asked for a card
- Work through the Free Tier task page for the second $100
- Launch an EC2 instance with a key pair, or a Lightsail instance, and open the ports you need in the security group or Lightsail firewall
- Release unused public IPv4 addresses and delete resources before the 6 months end
source_en: AWS Free Tier page and Free Tier FAQs (read 2026-11-23) + AWS News Blog (2026-09-16) + AWS docs Sign up for AWS (new) + Lightsail billing FAQ (2026-11-23) + The Proof Desk review (2026-10-09)
---
2026版Free Tier分Free与Paid plan：新客默认Free plan得$100额度，再按控制台任务试用基础服务（EC2、Bedrock playground、成本预算、Lambda、RDS）最多再得$100，合计$200，6个月内或额度用完为止。Free plan可开90+项服务中的指定子集（EC2、S3、RDS、Aurora、DynamoDB、Bedrock等），另30+项Always Free按每月限额免费；不能开全部服务，也不参加Activate等其他推广额度。到期或用尽后账号关闭、数据保留90天，期内升级Paid可恢复，逾期删除。控制台给一段MCP提示词，可粘进Kiro、Claude Code、Cursor接上账号。公网IPv4自2024-02-01起$0.005/小时（约$3.65/月/个，Free plan先从额度扣）；Lightsail早年「3个月免费试用」已取消，改由额度抵扣。
