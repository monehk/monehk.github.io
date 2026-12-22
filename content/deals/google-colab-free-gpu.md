---
title: '[全球]Google Colab免费档：T4 GPU免费用，单次最长12小时、不保证有卡'
url: google-colab-free-gpu
category: ai
link: https://research.google.com/colaboratory/faq.html
domain: colab.research.google.com
brand: Google Colab
value: 免费 T4（不保证）
value_num: 6
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 免费 Jupyter 云笔记本：有 T4 级 GPU 可用但不保证、单次最长 12 小时、闲置断线；不用绑卡，Google 账号即可
regions: '[全球] 浏览器在线；部分地区访问不稳'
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
conditions: 只需 Google 账号，免绑卡；免费档 GPU 视库存分配、不保证；单次最长 12 小时、闲置断线；禁止挖矿、代理、多账号等滥用；部分地区需自备网络。
steps:
- 打开 colab.research.google.com，用 Google 账号新建笔记本
- 运行时 → 更改运行时类型，硬件加速器选 GPU
- 装依赖跑代码，跑完手动断开运行时省额度
- 需要稳定 GPU 再考虑 Pro／Pro+
risk: 免费 GPU 经常抢不到，官方明确「非常有限」且不保证；12 小时上限与闲置断线会中断长任务；滥用会封号；免费档不适合长时间训练。
source: Google Colab 官方 FAQ
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] Google Colab free tier: T4 GPU at no cost, 12-hour max, no guarantee'
value_en: Free T4 GPU
highlight_en: Free cloud Jupyter notebooks with T4-class GPUs (not guaranteed), 12-hour sessions and idle disconnects; no card needed, just a Google account.
regions_en: '[Global] Works in the browser; access is unstable in some regions'
conditions_en: A Google account is all you need, no card; free-tier GPUs depend on stock and are not guaranteed; 12-hour session cap and idle disconnects; no mining, proxies or multiple accounts; some regions need their own network access.
risk_en: Free GPUs are often unavailable, and Google explicitly calls access very limited and not guaranteed. The 12-hour cap and idle disconnects break long jobs. Abuse can get an account banned. The free tier is not suited to long training runs.
body_en: The official FAQ says Colab is entirely free, and the free tier offers "very limited" GPU access whose type and availability vary with stock, commonly a T4. Sessions last at most 12 hours, idle runtimes are disconnected, resources are not guaranteed and limits fluctuate. It suits small-model inference, coursework and light training. Mining, proxies, P2P, multiple accounts to bypass limits and similar abuse are banned. Paid Colab Pro includes 100 compute units a month and Pro+ 600 units, plus background runs of up to 24 hours.
steps_en:
- Open colab.research.google.com and create a notebook with your Google account
- Runtime, Change runtime type, then pick GPU as the hardware accelerator
- Install dependencies and run your code, then disconnect the runtime to save quota
- Move to Pro or Pro+ if you need a reliable GPU
source_en: Google Colab official FAQ
---
官方 FAQ 写明 Colab 完全免费，免费档提供「非常有限」的 GPU 访问，类型与可用性随库存变化，常见为 T4；单次会话最长 12 小时，闲置会被断开，资源不保证、额度会浮动。适合跑小模型推理、课程作业与轻量训练；禁止挖矿、代理、P2P、多账号绕过限制等。付费 Pro 每月 100 compute units，Pro+ 600 units，并能后台跑 24 小时。
