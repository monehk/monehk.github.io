---
title: '[全球]CreateOS Sandbox新号送500 credits：Firecracker微VM按秒计费、出站$0'
url: createos-sandbox-500-credits
category: cloud
link: https://createos.sh/products/sandbox
domain: createos.sh
brand: CreateOS
value: 新号500 credits（官方未公布折算）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: CreateOS Sandbox官网写明新账号送500 free credits：每台沙箱是独立内核的Firecracker微VM，按秒计vCPU与内存，出站流量不收每GB费用；免费档同时1台、滚动24小时可建10台。
regions: '[全球] createos.sh，注册即用；机房在EU/US隔离区'
kyc_level: none
start: ''
end: ''
conditions: 注册CreateOS账号即得500 credits；免费档同时1台、24小时建10台；沙箱默认出站开放，设白名单后只放行列出的主机。
steps:
- 在createos.sh注册账号，创建API Key
- npm install @nodeops-createos/sandbox（或直接用REST/CLI）
- createSandbox起一台，如s-4vcpu-4gb配devbox:1镜像
- 跑完destroy，避免按秒计费继续累计
risk: 官方没写500 credits折多少美元，能跑多久要自己看账单；pause后内存与磁盘继续计费；免费档同时只有1台、每天建10台；没有公布SLA。
source: CreateOS Sandbox产品页与FAQ（2026-12-06实读：New accounts start with 500 free credits、Firecracker微VM、按秒计费、出站$0、免费档1台/24小时10台）+ 官方定价页（每vCPU·小时$0.03616363、内存$0.01159025、存储$0.0001584）
last_verified: '2026-12-06'
verified: true
draft: false
title_en: '[Global] CreateOS Sandbox: 500 free credits for new accounts (Firecracker micro-VMs, per-second billing, $0 egress)'
value_en: 500 credits for new accounts (USD value not published)
highlight_en: 'CreateOS Sandbox states that new accounts start with 500 free credits: every sandbox is a Firecracker micro-VM with its own kernel, billed per second for vCPU and memory, with no per-GB egress fee; the Free plan allows 1 running sandbox and 10 created per rolling 24 hours.'
regions_en: '[Global] createos.sh, sign up and go; EU and US isolated regions'
conditions_en: Register a CreateOS account for the 500 credits; the Free plan allows 1 running sandbox and 10 per 24 hours; outbound is open by default until you set an egress allowlist.
risk_en: CreateOS does not publish how many dollars 500 credits are worth, so check the bill; paused sandboxes still pay for memory and disk; the Free plan is one sandbox at a time and 10 a day; no SLA is published.
body_en: 'CreateOS Sandbox runs each workload in a Firecracker micro-VM with its own kernel; the official FAQ says new accounts start with 500 free credits. Billing is per second: $0.03616363 per vCPU-hour, $0.01159025 per GiB-hour of memory and $0.0001584 per GB-hour of storage, with no per-GB egress fee (each sandbox gets a 50 GiB outbound budget); a paused sandbox stops vCPU billing while memory and disk keep charging. The Free plan allows one running sandbox and 10 created per rolling 24 hours; CreateOS publishes no credits-to-dollar rate, so how long 500 credits last depends on your bill.'
steps_en:
- Register at createos.sh and create an API key
- Install @nodeops-createos/sandbox, or use the REST API or CLI
- Create a sandbox such as s-4vcpu-4gb with the devbox:1 image
- Destroy it when done so per-second billing stops
source_en: 'CreateOS Sandbox product page and FAQ (read 6 December 2026: new accounts start with 500 free credits, Firecracker micro-VMs, per-second billing, $0 egress, Free plan 1 running / 10 created per 24 hours) plus the official pricing page (per vCPU-hour $0.03616363, memory $0.01159025, storage $0.0001584)'
brand_en: CreateOS
---
CreateOS Sandbox把每个负载放进一台自带内核的Firecracker微VM，官方FAQ写明New accounts start with 500 free credits。计费按秒：每vCPU·小时$0.03616363、每GiB·小时内存$0.01159025、每GB·小时存储$0.0001584，出站每GB $0（每台沙箱50GiB出站额度）；paused只停vCPU计费，内存与磁盘照计。免费档同时1台、滚动24小时建10台；官方未公布credits与美元的换算，能跑多久以控制台账单为准。
