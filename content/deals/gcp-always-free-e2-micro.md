---
title: '[全球]Google Cloud永久免费：1台e2-micro+30GB标准盘（限3个美国区域）'
url: gcp-always-free-e2-micro
category: cloud
link: https://docs.cloud.google.com/free/docs/free-cloud-features
domain: cloud.google.com
brand: Google Cloud
value: e2-micro + 30GB 标准盘 + 1GB 出站/月（$0，长期）
value_num: 0
cost: 免费试用
value_tier: low
utility: true
backlogged: false
highlight: Free Tier无截止日期：每月1台非抢占式e2-micro（us-west1／us-central1／us-east1任选）、30GB标准永久磁盘、1GB北美出站流量，另含Cloud Run、BigQuery、Cloud Storage 5GB等20+项每月免费额度
regions: '[全球] 需Google Cloud账单账户；e2-micro仅限俄勒冈、爱荷华、南卡罗来纳3个美国区域'
kyc_level: none
identity_requirement: email
residency_requirement: none
phone_requirement: none
funding_requirement: card_verify
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 需有效且状态良好的Cloud账单账户（新客经$300试用开户时须绑信用卡或其他付款方式，部分国家还要验证银行账户，会有$0–1临时授权）；签了议价合同的账户不适用；e2-micro只能开在us-west1、us-central1、us-east1；免费额度按账单账户计、每月重置不累计。
steps:
- 打开 console.cloud.google.com/freetrial，用 Google 账号注册并建账单账户（需绑卡验证）
- 在 Compute Engine 新建实例，机型选 e2-micro，区域选 us-west1、us-central1 或 us-east1
- 启动盘选标准永久磁盘，总容量控制在 30GB 以内
- 在结算报告的「Other savings」列确认免费额度抵扣，超出部分按标准价计费
risk: 免费额度严格按区域、机型与磁盘类型匹配，选错区域、机型或用SSD／平衡盘都会照常计费；每月出站只有1GB且不含中国、澳大利亚目的地，超出按量收费；外部IPv4地址是否另计费，免费计划页未写明（待核实）；$300试用结束不升级付费账户，账单账户关闭、资源停止，30天宽限期后删除。
source_url: https://docs.cloud.google.com/free/docs/free-cloud-features
source: Google Cloud 官方免费计划文档 Free Google Cloud features and trial offer（2026-12-05 实读，页面更新于 2026-12-04：Free Tier 无截止日期、e2-micro 限 us-west1/us-central1/us-east1、30 GB-月标准永久磁盘、每月 1GB 北美出站不含中国与澳大利亚、Cloud Storage 5GB-月仅美国 3 区、额度不结转、提前 30 天通知可调整、开户需付款方式验证）
last_verified: '2026-12-05'
verified: true
draft: false
title_en: '[Global] Google Cloud always free: one e2-micro VM + 30GB standard disk (three US regions only)'
value_en: e2-micro + 30GB standard disk + 1GB egress a month ($0, ongoing)
highlight_en: 'No end date: one e2-micro a month in us-west1, us-central1 or us-east1, 30GB of standard disk and 1GB of North America egress. Plus 20+ other free products.'
regions_en: '[Global] Needs a Google Cloud billing account; the e2-micro runs only in the Oregon, Iowa and South Carolina US regions'
conditions_en: An active billing account in good standing (new customers opening one through the $300 trial must add a credit card or other payment method, some countries also verify a bank account, with a $0-1 temporary hold); accounts on negotiated pricing contracts are excluded; the e2-micro must run in us-west1, us-central1 or us-east1; allowances are per billing account and reset monthly without accumulating.
risk_en: The free usage only applies to the exact regions, machine type and disk type, so a different region, machine type or an SSD or balanced disk is billed normally; egress is only 1GB a month and excludes China and Australia, with overage billed; whether an external IPv4 address is charged is not stated on the free program page (unverified); if the $300 trial ends without upgrading to a paid account, the billing account closes, resources stop and they are deleted after a 30-day grace period.
body_en: 'The Google Cloud Free Tier has no end date and is counted per billing account each month: one non-preemptible e2-micro free by time (up to the hours in the month, combined across the three regions), 30 GB-months of standard persistent disk and 1GB of egress from North America to all destinations except China and Australia. It also covers 5 GB-months of Cloud Storage (us-east1, us-west1 and us-central1 only), 2 million Cloud Run requests, 1 TiB of BigQuery queries and 10 GiB of storage, 5GB of Cloud Shell disk and more; GPUs and TPUs are excluded. Allowances do not roll over, usage above them is billed at standard rates, and Google can change the offer with 30 days'' notice.'
steps_en:
- Open console.cloud.google.com/freetrial, sign up with a Google account and create a billing account (card verification required)
- Create a Compute Engine instance with machine type e2-micro in us-west1, us-central1 or us-east1
- Choose a standard persistent disk as the boot disk and keep the total within 30GB
- Check the Other savings column in billing reports to confirm the free usage; anything above it is billed at standard rates
source_en: 'Google Cloud official Free Google Cloud features and trial offer documentation (read 2026-12-05, page updated 2026-12-04: no end date, e2-micro in us-west1/us-central1/us-east1, 30 GB-months standard persistent disk, 1GB North America egress excluding China and Australia, 5 GB-months Cloud Storage in three US regions, no rollover, changes with 30 days'' notice, payment method verification at sign-up)'
---
Google Cloud Free Tier没有截止日期，按账单账户每月计：1台非抢占式e2-micro按时长免费（当月总小时数内，三个区域合并计算）、30GB-月标准永久磁盘、每月1GB从北美到各地的出站流量（不含中国、澳大利亚）。另含Cloud Storage 5GB-月（仅us-east1／us-west1／us-central1）、Cloud Run每月200万次请求、BigQuery每月1TiB查询与10GiB存储、Cloud Shell 5GB持久盘等；GPU、TPU不在免费范围。额度不结转，超出部分按标准价计费，官方可提前30天通知调整。
