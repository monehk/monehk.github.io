---
title: '[全球]Contabo黑五：Cloud VPS Plus 2（2核EPYC/4GB/75GB NVMe）€7.20/月锁价24个月'
url: contabo-black-friday-2026
category: cloud
link: https://contabo.com/en/black-friday/
domain: contabo.com
brand: Contabo
value: 24个月省€43.20（20%off，锁价两年）
value_num: 43
cost: 需要充值
value_tier: mid
utility: false
backlogged: false
highlight: 新推的 Performance 入门款 2 AMD EPYC vCPU / 4GB / 75GB NVMe / 300Mbit / 不限流量，24 个月合约 €7.20 月均（不含税，原 €9.00）；Core VPS 4 起 €4.40、Max Performance VDS 起 €43.20
regions: '[全球] 欧盟机房免费，英国等部分机房另加月费（Plus 2 选英国 +€2.54/月）'
kyc_level: none
start: ''
end: ''
conditions: 必须选24个月合约才享折扣，一次性预付；价格不含VAT，欧盟机房免费、其他机房加月费；出站流量受公平使用政策，异常高占用会被限速；最短续约周期与首期相同，后付费需提前4周取消。
steps:
- 打开 contabo.com/en/black-friday/ 看 Cloud VPS Plus 2 的 24 个月价
- 下单页选机房（欧盟免费，英国等地加价）与 24 个月合约，核对含税总价
- 付款后用邮件里的 root 密码 SSH 登录，或导入 SSH 公钥重装
- 需要放行端口就到控制台的 Firewall 加规则（默认入站全丢）
risk: 便宜的代价是锁两年预付费，Plus 2 24 个月合计约€172.80；共享 vCPU 超售与线路质量需自测，别放对 IO/延迟敏感的生产库；「Unlimited」出站受公平使用政策；非欧盟机房与税费会加价；预付费中途退订不退款。
source_url: https://www.nodeseek.com/post-1074425-1
source: Contabo 官方黑五页与 VPS 产品页（2026-11-24 实读：€7.20/24 个月、Core €4.40、VDS €43.20、英国机房 +€2.54）+ 官方 docs.contabo.com（IP 分配 1 IPv4 + /64 IPv6、SSH root、防火墙端口、快照）+ NodeSeek 帖（2026-11-23，含三年账单口径）
last_verified: '2026-11-24'
verified: true
draft: false
title_en: '[Global]Contabo Black Friday: €7.20/mo, locked 24mo'
value_en: €43.20 saved over 24 months (20% off, price locked for two years)
highlight_en: The new Performance entry plan gives 2 AMD EPYC vCPU, 4GB RAM, 75GB NVMe, a 300Mbit port and unlimited traffic for €7.20 a month averaged over a 24-month term (€9.00 before), with Core VPS from €4.40 and Max Performance VDS from €43.20
regions_en: '[Global] EU locations are free; some, such as the UK, add a monthly surcharge (Plus 2 in the UK is €2.54 more)'
conditions_en: The discount requires the 24-month term, paid up front; prices exclude VAT, EU locations are free and others add a surcharge; outbound traffic falls under a fair usage policy and disruptive usage can be throttled; the minimum renewal term equals the first term, and post-paid contracts need four weeks' notice.
risk_en: The low price is a two-year prepayment, about €172.80 in total for Plus 2; shared vCPU cores mean noisy neighbours and route quality you should test yourself, so keep latency-sensitive production databases elsewhere; unlimited outbound traffic is subject to fair use; non-EU locations and taxes add cost; prepaid terms are not refunded on cancellation.
body_en: 'This year''s headline plan is Cloud VPS Plus 2: 2 AMD EPYC vCPU, 4GB RAM, 75GB NVMe, a 300Mbit/s port and unlimited traffic subject to a fair usage policy. A 24-month term averages €7.20 a month excluding VAT (€8.71 with 21% VAT) against a €9.00 list price, saving €43.20 and locking that price for two years; 12 months is €7.65 a month (15% off) and 1, 3 or 6 month terms get no discount. Core VPS starts at €4.40 a month on 24 months (4 vCPU, 8GB, 100GB SSD, 200Mbit) and Max Performance VDS at €43.20 (6 dedicated cores, 24GB, 180GB NVMe). Every KVM instance includes one static IPv4 plus a /64 IPv6, root SSH with key injection, a free network-level firewall that drops all inbound traffic until you open ports (any port from 0 to 65535), 30-day snapshots, a VNC console and DDoS protection; Windows is an add-on licence. New monthly contracts for Cloud VPS 4 carry a one-time setup fee.'
steps_en:
- Open contabo.com/en/black-friday/ and look at the 24-month price for Cloud VPS Plus 2
- On the order page pick a location (EU is free, the UK and others cost more) and the 24-month term, then check the tax-inclusive total
- Log in over SSH as root with the emailed password, or reinstall with your own SSH key
- Open the ports you need in the control panel firewall, which drops all inbound traffic by default
source_en: 'Contabo official Black Friday and VPS pages (read 24 November 2026: €7.20 on 24 months, Core from €4.40, VDS from €43.20, UK location +€2.54) + official docs.contabo.com (1 IPv4 and /64 IPv6, root SSH, firewall ports, snapshots) + NodeSeek thread (23 November 2026)'
---
黑五主推Cloud VPS Plus 2：2 AMD EPYC vCPU、4GB RAM、75GB NVMe、300Mbit/s端口、不限流量（出站受公平使用政策）；24个月合约€7.20/月（不含VAT，含21%VAT €8.71），原价€9.00，省€43.20并锁价两年；12个月€7.65/月（省15%），1/3/6个月不打折。同期Core VPS 24个月€4.40/月起（4 vCPU/8GB/100GB SSD/200Mbit），Max Performance VDS €43.20/月起（6核/24GB/180GB NVMe）。每台KVM含1个静态IPv4 + /64 IPv6、root SSH与SSH密钥注入、免费网络层防火墙（入站默认全丢，可放行0–65535任意端口）、快照30天、VNC控制台、DDoS防护；可装Windows（另购授权）。新购Cloud VPS 4的月付合同收一次性初装费。
