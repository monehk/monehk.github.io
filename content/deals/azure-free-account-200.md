---
title: '[全球]Azure免费账号：$200额度30天+12个月免费虚拟机+65项永久免费（卡验证不扣费）'
url: azure-free-account-200
category: cloud
link: https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account
domain: azure.microsoft.com
brand: Microsoft Azure
value: $200 额度 + 12 个月免费虚拟机
value_num: 200
cost: 真正免费
value_tier: high
utility: false
backlogged: false
highlight: 注册送 $200 额度用于任意服务 30 天；12 个月内每月各 750 小时 B1s／B2pts v2／B2ats v2 突发型虚拟机（Linux 或 Windows），另有 20+ 项热门服务免费、65+ 项永久免费
regions: '[全球] 需账单地址所在国在支持列表；中国、印度直接注册按量付费不享 12 个月免费'
kyc_level: none
start: ''
end: ''
conditions: 仅新客户且此前没拿过12个月免费额度；需手机号+非预付卡（香港、巴西只收信用卡）+Microsoft或GitHub账号，账单国家须在支持列表；$200额度30天有效不结转；30天内不升级PAYG就停用，升级后12个月免费额度继续；免费额度按月重置不累计；公网IP与出站流量另计费，先从$200扣。建VM时生成SSH密钥或设密码即可直连，NSG可放行任意端口、默认只开22。
steps:
- 打开 azure.microsoft.com/en-us/pricing/purchase-options/azure-account，点 Try Azure for free
- 用 Microsoft 或 GitHub 账号登录，填手机号与非预付卡做验证（$1 预授权会退回）
- 创建 B1s 或 B2ats v2 虚拟机，系统选 Linux，生成 SSH 密钥
- 在 NSG 入站规则里放行需要的端口（22、80、443 等）
- 30 天内决定是否升级 PAYG；不升级就把 VM 与磁盘删掉，避免占额度
risk: 忘删 VM 与磁盘照样消耗额度，额度用完服务停用；30 天后不转 PAYG 账号被停；公网 IP、出站流量、Premium 磁盘都不在免费项里；免费 VM 是突发型 B 系列，CPU 积分用完会降速，不适合常驻重负载；每个账号只能享受一次 12 个月免费，重开无效。
source_url: https://learn.microsoft.com/en-us/azure/cost-management-billing/manage/create-free-services
source: Microsoft Learn「Create free services with Azure free account」（2026-11-23 实读：$200 30 天、750 小时 B1s/B2pts v2/B2ats v2、任意区域）+ Azure 官方免费账号购买页与 FAQ（卡验证 $1、需转 PAYG、12 个月仅新客、65+ Always Free）+ Azure 免费服务清单（20+ 项 12 个月 + 65+ 项永久免费）+ Costbrake 复核（2026-11-10）
last_verified: '2026-11-23'
verified: true
draft: false
title_en: '[Global] Azure free account: $200 for 30 days + 12 months of free VMs + 65 always-free services (card verified, not charged)'
value_en: $200 credit + 12 months of free VMs
highlight_en: $200 of credit for any service for 30 days; for 12 months, 750 hours a month each of B1s, B2pts v2 and B2ats v2 burstable Linux or Windows VMs, plus 20+ popular services free and 65+ always free
regions_en: '[Global] Billing country must be supported; signing up directly to pay-as-you-go in China or India does not get the 12-month free services'
conditions_en: New customers without a previous 12-month free account; a phone, a non-prepaid card (credit only in Hong Kong and Brazil) and Microsoft or GitHub sign-in, with a supported billing country; $200 lasts 30 days without rollover; service stops within 30 days without pay-as-you-go, which keeps the 12 months; monthly free amounts do not accumulate; public IPs and egress bill separately, taken from the $200 first. VMs connect by SSH key or password with network security groups you open, 22 by default.
risk_en: Forgotten VMs and disks keep drawing on the credit until the services are disabled; not upgrading within 30 days stops the account; public IPs, egress and premium disks are not free; the free VMs are burstable B-series that slow down when CPU credits run out; each person gets the 12-month offer once.
body_en: 'Per the November 2026 terms: new customers get $200 for 30 days on any service outside third-party Marketplace, forfeited at expiry, plus 750 hours a month each of B1s, B2pts v2 (Arm) and B2ats v2 (AMD) burstable VMs for 12 months on Linux or Windows, shareable across instances, with 20+ popular services on monthly free amounts and 65+ Always Free. The 750 hours are per VM size, not per machine. Signup needs a phone, a non-prepaid card and a Microsoft or GitHub account, with a $1 authorisation that is returned. Within 30 days, or on spending the credit, you must move to pay-as-you-go to keep the 12 months or lose the services.'
steps_en:
- Open azure.microsoft.com/en-us/pricing/purchase-options/azure-account and choose Try Azure for free
- Sign in with a Microsoft or GitHub account and verify with a phone number and non-prepaid card ($1 hold is reversed)
- Create a B1s or B2ats v2 VM with Linux and an SSH key
- Allow the ports you need in the NSG inbound rules (22, 80, 443 and so on)
- Decide on pay-as-you-go within 30 days; if not, delete the VM and disks so they stop using credit
source_en: Microsoft Learn Create free services with an Azure free account (read 2026-11-23) + Azure free account purchase page and FAQ + Azure free services list + Costbrake review (2026-11-10)
---
官方2026-11口径：新客送$200额度，30天内可用于除第三方Marketplace外任意服务，到期作废。12个月内每月各750小时B1s、B2pts v2（Arm）、B2ats v2（AMD）突发型虚拟机，Linux与Windows都算，可按多台实例分摊；另有20+项热门服务每月免费额度、65+项Always Free长期有效。750小时是同一机型总时长、不是每台各送。注册要手机号、非预付信用卡或借记卡、Microsoft或GitHub账号，验证可能压$1预授权后退回。30天内或额度用尽后须转按量付费（PAYG）才能继续拿12个月免费额度，否则停用。
