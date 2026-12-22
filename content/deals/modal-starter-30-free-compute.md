---
title: '[全球]Modal Starter：每月$30免费算力，GPU按秒计费、可跑H100'
url: modal-starter-30-free-compute
category: ai
link: https://modal.com/pricing
domain: modal.com
brand: Modal
value: $30/月 免费算力
value_num: 30
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: Starter 计划 $0 月费、每月含 $30 compute，GPU／CPU／内存按秒计费，超出才付；可开 250 个容器、10 张并发 GPU
regions: '[全球] 云端 Python；需绑支付方式'
kyc_level: none
identity_requirement: none
residency_requirement: none
phone_requirement: none
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 需注册并绑定支付方式；$30 只覆盖 compute，Model API 另计费；超出按秒扣费；未用额度是否结转官方未说明；GPU 型号视库存。
steps:
- 用 GitHub／Google 注册 modal.com，绑定支付方式
- pip install modal 并运行 modal setup 完成授权
- 跑示例或到 modal.com/playground 直接开 GPU
- 在工作区设 budget 上限，防止超额
risk: 必须绑卡，超额会自动扣费；$30 不含 Model API 的 token 费用；免费额度不结转（官方未说明）；GPU 库存紧张时排队；忘记设 budget 容易超支。
source: Modal 官方定价页
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] Modal Starter: $30 of free compute every month, GPUs billed by the second'
value_en: $30/mo compute
highlight_en: The Starter plan has no monthly fee and includes USD 30 of compute a month for GPUs, CPUs and memory, billed by the second beyond that, with 250 containers and 10 concurrent GPUs.
regions_en: '[Global] Cloud Python; a payment method is required'
conditions_en: Sign up and add a payment method; the USD 30 covers compute only, while Model APIs bill separately; usage beyond it is charged by the second; rollover of unused credit is not stated; GPU types depend on stock.
risk_en: A card is mandatory and overages are charged automatically. The USD 30 does not cover Model API tokens. Unused credit does not roll over, though this is not stated officially. GPU stock can queue. Without a budget you can overspend easily.
body_en: 'The pricing page states that Starter includes USD 30 of compute a month (GPUs, CPUs and memory all count) with no monthly fee, and you pay only for what exceeds it. It includes 3 seats, 250 containers, 10 concurrent GPUs and 1TiB of free egress a month. Per-second prices: T4 USD 0.00015/s (about USD 0.54/hour), L4 about USD 0.74, A100 80GB about USD 2.69, H100 about USD 4.29 and B200 about USD 7.49. Model APIs bill per token from the first request and are not covered by the USD 30. A payment method is required, and the docs do not say whether unused credit rolls over.'
steps_en:
- Sign up at modal.com with GitHub or Google and add a payment method
- pip install modal and run modal setup to authenticate
- Run a sample or open a GPU directly at modal.com/playground
- Set a workspace budget so you cannot overspend
source_en: Modal official pricing page
---
官方定价页写明 Starter 每月含 $30 compute（GPU、CPU、内存都算），$0 月费，超出自付；3 个席位、250 个容器、10 张并发 GPU、每月 1TiB 免费出网。价格按秒：T4 $0.00015/秒（≈$0.54/小时）、L4 ≈$0.74、A100 80GB ≈$2.69、H100 ≈$4.29、B200 ≈$7.49。Model API 按 token 另计、从第一次请求就收费，不吃这 $30。需绑支付方式才能用，官方未写额度是否结转。
