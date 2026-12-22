---
title: '[全球]Lightning AI免费档：1个免费CPU Studio（50GB存储，每4小时重启）'
url: lightning-ai-free-gpu-hours
category: ai
link: https://lightning.ai/pricing
domain: lightning.ai
brand: Lightning AI
value: 1 个免费 CPU Studio（50GB 持久存储）
value_num: 0
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: 免费档给 1 个 CPU Studio，浏览器里跑 VS Code / JupyterLab，含 50GB 持久存储，免绑卡；免费 Studio 每 4 小时要重启一次，适合临时开发，不是常开 VPS
regions: '[全球] 浏览器里直接用；GPU 不在免费档内'
kyc_level: none
identity_requirement: email
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 免费档免绑卡，注册即可开 1 个 CPU Studio；含 50GB 持久存储；免费 Studio 每 4 小时重启一次；GPU 实例按小时计费，不在免费范围；需要更多算力要绑卡并转付费。
steps:
- 打开 lightning.ai 注册（邮箱即可，不用绑卡）
- 新建一个 Studio，选 CPU 实例
- 在浏览器里的 VS Code / JupyterLab 写代码，文件存在 50GB 持久存储里
- 注意每 4 小时会重启一次，长任务先存 checkpoint
- 要 GPU 就得绑卡转付费，免费档不含 GPU
risk: 免费档每 4 小时强制重启，长任务会被打断，必须自己存进度；50GB 是持久存储上限，超出要付费；GPU 一律收费，不要把这条当成免费 GPU 时数；重启后环境会重置，依赖要重装或写进 setup 脚本。
source_url: https://lightning.ai/pricing
source: Lightning AI 官方定价页（2026-12-22 复核：免费档 1 个 CPU Studio、50GB 持久存储、每 4 小时重启、免绑卡；GPU 按小时计费）。此前条目写的「注册送 5 credits、绑卡再 25、约 50 GPU 小时」在官方页查无实据，已按官方口径重写。
last_verified: '2026-12-22'
verified: true
draft: false
title_en: '[Global] Lightning AI free tier: one free CPU Studio, 50GB storage, 4-hour restarts'
value_en: One free CPU Studio (50GB persistent storage)
highlight_en: The free tier gives one CPU Studio with VS Code and JupyterLab in the browser plus 50GB of persistent storage and no card; the free Studio restarts every 4 hours, so it suits short sessions rather than an always-on server
regions_en: '[Global] Runs in the browser; GPUs are not part of the free tier'
conditions_en: No card for the free tier, one CPU Studio per account with 50GB of persistent storage; the free Studio restarts every 4 hours; GPU instances are billed hourly and are not free; more compute needs a card and a paid plan.
risk_en: The free Studio restarts every 4 hours and long jobs get cut, so checkpoint your work; 50GB is the persistent storage cap; GPUs are always billed, so this is not free GPU hours; the environment resets on restart, so keep dependencies in a setup script.
body_en: 'Lightning AI is a browser-based development platform: a Studio is a container with VS Code or JupyterLab attached. The free tier gives one CPU Studio with 50GB of persistent storage and needs no card, which is enough for small scripts, notebooks and course work. The catch is the 4-hour restart: the free Studio is recycled every four hours, so anything long-running has to checkpoint and the environment resets. GPUs are billed hourly and are not part of the free tier, so treat this as a free dev box, not free GPU hours.'
steps_en:
- Sign up at lightning.ai with an email, no card needed
- Create a Studio on a CPU instance
- Work in the browser VS Code or JupyterLab; files persist in the 50GB storage
- Remember the free Studio restarts every 4 hours, so checkpoint long jobs
- GPUs need a card and a paid plan; the free tier has none
source_en: 'Lightning AI official pricing page (rechecked 22 December 2026: one free CPU Studio, 50GB persistent storage, restarts every 4 hours, no card; GPUs billed hourly). The earlier "5 credits on signup plus 25 with a card, about 50 GPU hours" wording could not be found on the official page and has been replaced.'
---
Lightning AI 是浏览器里的开发平台：一个 Studio 就是一个带 VS Code 或 JupyterLab 的容器。免费档给 1 个 CPU Studio 和 50GB 持久存储，不用绑卡，写小脚本、跑 notebook、做课程作业都够用。真正的限制是每 4 小时重启一次：免费 Studio 到点会被回收，长任务要自己存 checkpoint，环境也会重置。GPU 按小时计费，不在免费档内，所以这条是「免费开发机」，不是「免费 GPU 时数」。
