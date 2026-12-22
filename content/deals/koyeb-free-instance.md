---
title: '[全球]Koyeb免费实例：512MB/0.1vCPU（需绑卡，注册扣Pro折算）'
url: koyeb-free-instance
category: cloud
link: https://www.koyeb.com/docs/reference/instances
domain: koyeb.com
brand: Koyeb
value: 1 台免费 Web Service（512MB / 0.1 vCPU / 2GB SSD）
value_num: 0
cost: 免费试用
funding_requirement: card_verify
value_tier: low
utility: true
backlogged: false
highlight: 每组织 1 台免费 Web Service：512MB / 0.1 vCPU / 2GB SSD，仅法兰克福或华盛顿；但必须绑卡，注册时按 Pro（$29/月）折算扣当月剩余天数，$29 只是预授权会撤销，之后可降到 Starter；free 实例本身官方承诺不收费
regions: '[全球] 免费实例只能部署在法兰克福或华盛顿 D.C. 二选一'
kyc_level: none
identity_requirement: email
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 必须绑有效信用卡（官方：防滥用）；注册时先做 $29 预授权（立即撤销，0–21 天看发卡行退回），随后按所选 Pro 计划折算扣当月剩余天数，可在 Usage and billing 里降到 Starter；每组织只能 1 台免费实例，不能做 Worker、不能挂卷、不能自定义扩缩，1 小时无流量缩容到 0；免费 Postgres 另限 5 小时活跃/1GB。
steps:
- 在 koyeb.com 注册并绑一张信用卡
- 留意注册页默认选中的是 Pro（$29/月），会按当月剩余天数折算扣费
- 创建 Web Service 时选 Free 实例类型（512MB / 0.1 vCPU / 2GB SSD），区域选法兰克福或华盛顿
- 进 Usage and billing 把计划降到 Starter，避免继续按 Pro 计费
- 部署后注意 1 小时无流量会缩容到 0，下次请求再拉起
risk: 这条不是「免绑卡免费」：不绑卡用不了，注册即按 Pro 折算扣一笔（不是只有 $29 预授权），忘了降级就继续按月计费；$29 预授权虽然会撤销，但发卡行可能压 7–21 天才退回；免费实例不能当 Worker、不能挂持久卷、1 小时无流量缩容，只适合 demo 和预览。
source_url: https://www.koyeb.com/docs/faqs/pricing
source: Koyeb 官方文档（2026-12-22 实读）：docs/reference/instances「Each Free Instance provides 512MB of RAM, 0.1 vCPU, and 2GB of SSD. Each organization is limited to one Free Instance」、仅 Frankfurt 或 Washington D.C.、不能做 Worker/挂卷/自定义扩缩、1 小时无流量 scale to zero；docs/faqs/pricing「We require a credit card… placing a $29 pre-authorization hold and immediately canceling it」、「Am I charged when I enter my credit card? Yes… we also charge you the pro-rated amount for the plan you select. For instance, when signing up, the selected plan is Pro」、「You will never be charged when using the free web Service」、免费 Postgres 5 小时活跃/1GB
last_verified: '2026-12-22'
verified: true
draft: false
title_en: '[Global] Koyeb free instance: 512MB / 0.1 vCPU, but a card and a pro-rated Pro charge'
value_en: One free web service (512MB / 0.1 vCPU / 2GB SSD)
highlight_en: One free web service per organization with 512MB RAM, 0.1 vCPU and 2GB SSD in Frankfurt or Washington, D.C.; a card is required, signup charges the pro-rated Pro amount for the rest of the month, the $29 is only a pre-authorization hold that is cancelled, and the free instance itself is never charged
regions_en: '[Global] The free instance runs only in Frankfurt or Washington, D.C.'
conditions_en: A valid credit card is required (anti-abuse); signup places a $29 pre-authorization that is immediately cancelled (the hold clears in 0–21 days depending on the issuer) and then charges the pro-rated amount for the selected Pro plan for the rest of the month, which you can downgrade to Starter in Usage and billing; one free instance per organization, no Worker services, no volumes, no custom scaling, and it scales to zero after an hour without traffic; the free Postgres is limited to 5 active hours and 1GB.
risk_en: 'This is not a no-card freebie: without a card you cannot start, signup charges the pro-rated Pro amount (more than just the $29 hold), and forgetting to downgrade keeps the monthly charge; the $29 hold can take 7–21 days to clear; the free instance cannot run workers, cannot attach persistent volumes and scales to zero after an hour, so it suits demos and previews only.'
body_en: 'Koyeb is a PaaS for web services and jobs. Each organization gets one free instance with 512MB of RAM, 0.1 vCPU and 2GB of SSD, deployable only in Frankfurt or Washington, D.C., with no Worker services, no volumes and no custom scaling; it scales to zero after an hour without traffic. The catch is billing: a credit card is mandatory, signup places a $29 pre-authorization hold that is immediately cancelled and then charges the pro-rated amount for the plan selected at signup, which is Pro at $29 a month, so you pay for the remaining days of the current month unless you downgrade to Starter in Usage and billing. Koyeb states the free web service itself is never charged.'
steps_en:
- Sign up at koyeb.com and add a credit card
- 'Check the plan selected at signup: Pro at $29 a month is the default and is charged pro-rated for the rest of the month'
- Create a Web Service on the Free instance type (512MB / 0.1 vCPU / 2GB SSD) in Frankfurt or Washington, D.C.
- Downgrade to Starter in Usage and billing so you stop paying for Pro
- Expect the instance to scale to zero after an hour without traffic
source_en: 'Koyeb official docs (read 22 December 2026): docs/reference/instances — "Each Free Instance provides 512MB of RAM, 0.1 vCPU, and 2GB of SSD. Each organization is limited to one Free Instance", Frankfurt or Washington D.C. only, no Worker services, no volumes, no custom scaling, scales to zero after an hour without traffic; docs/faqs/pricing — "We require a credit card … placing a $29 pre-authorization hold and immediately canceling it", "Am I charged when I enter my credit card? Yes … we also charge you the pro-rated amount for the plan you select. For instance, when signing up, the selected plan is Pro", "You will never be charged when using the free web Service", free Postgres limited to 5 active hours and 1GB'
---
Koyeb 是跑 Web Service 和 Job 的 PaaS。每个组织可拿 1 台免费实例：512MB 内存、0.1 vCPU、2GB SSD，只能部署在法兰克福或华盛顿 D.C.，不能做 Worker、不能挂持久卷、不能自定义扩缩，1 小时没有流量就缩容到 0。真正的门槛在账单：必须绑信用卡，注册时先做一次 $29 预授权（立即撤销，发卡行可能压 7–21 天才退回），随后按注册时选中的计划折算扣当月剩余天数——默认就是 Pro（$29/月），所以不手动降到 Starter 就会真的付钱。Koyeb 官方写明 free Web Service 本身不收费。适合放个 demo 或预览站，别当长期免费主机。
