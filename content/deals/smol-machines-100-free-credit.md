---
title: '[全球]smol machines新号送$100云额度：免绑卡、无卡限4台'
url: smol-machines-100-free-credit
category: ai
link: https://smolmachines.com/pricing
domain: smolmachines.com
brand: smol machines
brand_en: smol machines
value: 一次性 $100 用量额度（免绑卡）
value_num: 100
cost: 真正免费
value_tier: high
utility: false
backlogged: false
highlight: 官网实读：新号一次性 $100 额度、免绑卡；1 vCPU/1 GB 跑满约 941 机器小时，但无卡同时只能 4 台、单机 4 vCPU
meta_desc: 'smol machines 新号一次性送 $100 云额度、免绑卡：1 vCPU/1 GB 约 941 机器小时；但无卡同时最多 4 台、单机 4 vCPU，加卡才升到 20 台。'
regions: '[全球] 官方未列开放地区；大陆能否注册官方没写'
kyc_level: none
identity_requirement: email
residency_requirement: none
phone_requirement: none
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: '新号一次性 $100，用完不补、不按月重置；免绑卡，但无卡账号同时最多 4 台运行、单机最多 4 vCPU（官方 API 报错示例另写 16 GB 内存 / 50 GB 磁盘），加卡并「已付过款或建号满一天」才升到套餐上限 20 台 / 8 vCPU，预付卡或别的账号用过的卡要付款后才升；邮箱密码注册验证邮箱前额度不发放、不能建机；同一天同域名或同网络批量注册，后注册的要先付款才发额度；standard 月费 $0；费率 base $0.04/机器小时 + $0.05/vCPU 小时 + $0.0162/GB 小时 + 磁盘 $0.0001/GB 小时 + 出网 $0.05/GB，每台最低计 1 分钟；须 18 岁以上。'
steps:
- 用邮箱密码或 Google 在 smolmachines.com/console 注册（邮箱注册先点验证邮件，不验证不发额度）
- 在 console 的 API Keys 建一把 key 并保存（只显示一次）
- 照官方示例调 api.smolmachines.com/v1/machines 建机，首次 exec 会自动开机
- 在 /console/usage 看余额与用量，用完前决定是否充值
risk: '邮箱未验证或同网络多号注册会冻结额度；AUP 禁挖矿与多号刷额度，违规停号；停机仍收磁盘费，删机才停；免费额度可能更短有效期。'
source_url: https://smolmachines.com/pricing
source: '官方页面 2026-12-14 实读：pricing（「New accounts start with $100.00 of free credit.」「Sign-up credit is granted once… it does not reset monthly」；base $0.04/机器小时、vCPU $0.05、内存 $0.0162/GB 小时、磁盘 $0.0001/GB 小时、出网 $0.05/GB；standard $0/20 台/8 vCPU/16 GB，单机磁盘「not published」）+ Cloud Quick Start docs/cloud（「no card needed to start」；邮箱注册「holds it until the address is verified」；无卡「up to 4 machines at once of up to 4 vCPU each」；加卡「once the account has paid or is a day old; with a prepaid card, or one already on another account, only once it has paid」；同域名/同网络多号「receive the credit later, once a payment has settled」）+ API Reference docs/cloud/api-reference（「On the free plan an account without a card is held to 4 vCPU per machine and 4 running machines」；拒绝示例「up to 4 vCPU, 16 GB memory and 50 GB disk per machine」）+ legal/terms（2026-11-30：smol machines, inc.；18 岁；beta；空闲对外服务机器可能自动停机；「promotional credits may expire sooner」）+ legal/refunds（2026-11-30：额度用完停建机、关账号余额作废）+ legal/aup（2026-07-17：禁挖矿、禁多号刷额度）+ console 页「$100 of free usage, no card required」'
last_verified: '2026-12-14'
verified: true
draft: false
title_en: '[Global] smol machines: $100 credit, no card'
value_en: $100 one-time credit (no card)
highlight_en: 'Official pages: a one-time $100 credit with no card, about 941 machine-hours on 1 vCPU and 1 GB, but only 4 machines at once and 4 vCPU each without a card'
regions_en: '[Global] No open-region list is published; mainland China is not addressed'
conditions_en: 'One-time $100 for a new account, not replenished and not reset monthly; no card needed, but a card-less account runs at most 4 machines at once and up to 4 vCPU per machine (the official API refusal example also names 16 GB memory and 50 GB disk), reaching the plan caps of 20 machines and 8 vCPU only after a card is added and the account has paid or is a day old, while a prepaid card or one already on another account lifts them only after payment; an email-and-password sign-up gets no credit and cannot create machines until the address is verified; when many accounts sign up from the same domain or network on one day, later ones receive the credit only after a payment settles; standard is $0 a month; rates are $0.04 per machine-hour plus $0.05 per vCPU-hour, $0.0162 per GB-hour, disk $0.0001 per GB-hour and egress $0.05 per GB, with a one-minute minimum per machine; you must be 18 or over.'
risk_en: 'Credit is held until the email is verified, and same-domain or same-network sign-ups on one day get it only after a payment; mining and multi-account credit farming are banned; a stopped machine still pays for disk; free credit may expire sooner.'
body_en: 'smol machines sells hardware-isolated Linux microVMs: each machine runs its own kernel rather than sharing the host as a container does, and the same engine is open source as smolvm on GitHub under Apache-2.0. A new account gets a one-time $100 credit that lands in its prepaid balance and is not reset monthly. Rates are metered separately: $0.04 per running machine-hour with a one-minute minimum, $0.05 per active vCPU-hour, $0.0162 per GB-hour of memory in use, $0.0001 per GB-hour of disk and $0.05 per GB of egress; on a fully loaded 1 vCPU and 1 GB that is $0.1062 an hour, so the $100 is roughly 941 machine-hours, about 39 days of one always-on machine, before disk and egress, and because CPU and memory bill on actual use a lighter workload stretches further; the standard plan is $0 a month with 20 machines at 8 vCPU and 16 GB each, but without a card an account can run only 4 machines at once and up to 4 vCPU per machine (a stopped machine does not count among those 4 running ones, while the plan total counts every state, so a stopped machine still takes one of the 20 until it is deleted), and adding a card lifts the caps to the plan limits once the account has paid or is a day old; stopping a machine stops the base, CPU and memory charges while its disk keeps billing, so deleting it is what ends the cost. It is a beta service whose terms also let idle machines with published services be stopped and woken on the next request, so it is not a guarantee of an always-on server, and it is run by smol machines, inc. in the US with data processed there, under an AUP that requires export-control compliance and bans mining and multi-account credit farming.'
steps_en:
- Sign up at smolmachines.com/console with email and password or Google; an email sign-up gets no credit until the address is verified
- Create an API key under API Keys in the console and save it, since it is shown once
- Create a machine through api.smolmachines.com/v1/machines as in the docs; the first exec starts it
- Watch the balance and usage at /console/usage and decide whether to top up before it runs out
source_en: 'Official pages read 2026-12-14: pricing ("New accounts start with $100.00 of free credit.", "Sign-up credit is granted once... it does not reset monthly"; base $0.04 per machine-hour, $0.05 per vCPU-hour, $0.0162 per GB-hour memory, $0.0001 per GB-hour disk, $0.05 per GB egress; standard $0, 20 machines, 8 vCPU, 16 GB, disk not published) plus the Cloud Quick Start at docs/cloud ("no card needed to start", email sign-ups "holds it until the address is verified", "up to 4 machines at once of up to 4 vCPU each" without a card, "once the account has paid or is a day old; with a prepaid card, or one already on another account, only once it has paid", same-domain bulk sign-ups "receive the credit later, once a payment has settled") plus the API reference at docs/cloud/api-reference ("On the free plan an account without a card is held to 4 vCPU per machine and 4 running machines", refusal example "up to 4 vCPU, 16 GB memory and 50 GB disk per machine") plus legal/terms (2026-11-30: smol machines, inc., 18+, beta, idle published services may be stopped, promotional credits may expire sooner) plus legal/refunds (2026-11-30: machine operations declined once the balance is gone, closing the account forfeits the balance) plus legal/aup (2026-07-17: no mining, no multi-account credit farming) plus the console line "$100 of free usage, no card required"'
meta_desc_en: 'smol machines gives new accounts a one-time $100 credit with no card: about 941 machine-hours on 1 vCPU and 1 GB, but 4 machines at once and 4 vCPU each until a card is added.'
---
smol machines 卖的是硬件隔离的 Linux 微虚拟机：每台机器跑自己的内核，不是共享内核的容器，同一套引擎以 smolvm 开源在 GitHub（Apache-2.0）。新账号一次性送 $100 额度，直接进预付余额，不按月重置。费率分开算：机器运行中每小时 $0.04（最少计 1 分钟）+ 实际用掉的 vCPU 每小时 $0.05 + 实际占用内存每 GB 小时 $0.0162 + 磁盘每 GB 小时 $0.0001 + 出网每 GB $0.05；按 1 vCPU / 1 GB 跑满算是一小时 $0.1062，$100 约合 941 机器小时（约 39 天连开一台，不含磁盘和出网），CPU 和内存按实际消耗计，低负载能撑得更久；standard 档月费 $0、20 台机器、单机 8 vCPU / 16 GB，但没绑卡时同时只能跑 4 台、单机最多 4 vCPU（停机的不算在这 4 台里，套餐的总台数则按所有状态算，停机没删的仍占一台），加卡并且「已付过款或建号满一天」才放开到套餐上限；停机只停基础费、CPU 和内存，磁盘照样计费，删掉机器才停。它是 beta 服务，条款也写了有对外服务的空闲机器可能被自动停机、下次请求时再唤醒，所以别当 7×24 常驻服务器用。运营主体是美国的 smol machines, inc.，数据在美区处理，AUP 要求遵守美国出口管制、禁挖矿与多开账号刷额度。
