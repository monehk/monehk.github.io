---
title: '[法区]NeoHeberg 免费 VPS：0€/月、512MB+5GB SSD、免绑卡（纯 IPv6）'
url: neoheberg-free-vps-ipv6
category: cloud
link: https://neoheberg.fr/fr/prices
domain: neoheberg.fr
brand: NeoHeberg
value: 0€/月（IPv4 另加 €1.50/月）
value_num: 0
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 巴黎小机真免费：512MB 内存、5GB SSD、25% 个 vCPU、每月 250GB 流量、1 份自动备份、root 权限可自选系统，注册只要用户名＋邮箱＋密码、不绑卡；代价是只有公网 IPv6，要 IPv4 得另付 €1.50/月，而且是容器不是完整虚拟机。
regions: '[法国] 巴黎机房；仅公网 IPv6（无 IPv4、无 NAT 出站），需本地网络支持 IPv6 才能直连 SSH'
kyc_level: none
identity_requirement: email
residency_requirement: none
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
vowifi: n/a
start: ''
end: ''
conditions: 注册免绑卡但要用户名＋邮箱＋密码并过人机验证；只能 IPv6，要 IPv4 另付 €1.50/月；容器不是完整虚拟机，不能自定义内核；250GB/月流量、25% vCPU，只够小站与机器人。
steps:
- 打开 neoheberg.fr/fr/prices 看 VPS Free 档，点 Commencer gratuitement
- 用用户名＋邮箱＋密码注册，过人机验证（不绑卡）
- 创建实例时选系统、填 hostname、root 密码与 SSH 公钥
- 确认本机有 IPv6 再直连 SSH；没有就用 Cloudflare Tunnel 兜底
- 需要 IPv4 时在面板加 €1.50/月的独立地址
risk: '纯 IPv6 是硬门槛：家里网络没 IPv6 连 SSH 都进不去，得靠 Cloudflare Tunnel；GitHub 拉代码这类 IPv4-only 服务要另找路子；长期跑 CPU 任务会被限。'
source: NeoHeberg 官方 Tarifs 页 2026-12-01 实读（VPS Free：0 Coin / 0,00 €/mois / sans carte bancaire，512 Mo RAM、5 Go SSD、25% vCPU、250 Go 带宽/月、1 backup、root+OS 自选、IPv6 publique incluse，IPv4 另加 1,50 €/mois）
last_verified: '2026-12-01'
verified: true
draft: false
title_en: '[France] NeoHeberg free VPS: €0 a month, 512MB and 5GB SSD, no card (IPv6 only)'
value_en: €0 a month (IPv4 adds €1.50 a month)
highlight_en: 'A genuinely free box in Paris: 512MB RAM, 5GB SSD, 25% of a vCPU, 250GB of traffic a month, one automatic backup and root with a choice of OS; signup is a username, email and password with no card. The catch is IPv6 only — IPv4 costs €1.50 a month extra — and it is a container rather than a full VM.'
regions_en: '[France] Paris; public IPv6 only (no IPv4 and no NAT egress), so your own network needs IPv6 to SSH in directly'
conditions_en: Signup is card-free but needs a username, email and password plus a bot check; IPv6 only, with IPv4 at €1.50 a month; a container rather than a full VM, so no custom kernel; 250GB a month and 25% of a vCPU only suit small sites and bots.
risk_en: 'IPv6-only is the hard gate: without IPv6 at home even SSH fails, so a tunnel such as Cloudflare''s is needed; IPv4-only services like pulling from GitHub need another route; capacity is limited and long CPU or memory loads get throttled; the free terms can change.'
body_en: 'NeoHeberg lists its VPS Free as "Gratuit · 0 Coin · 0,00 € / mois · sans carte bancaire": 512MB of RAM, 5GB of SSD, 25% of one vCPU, 250GB of bandwidth a month, one automatic backup, root access with a choice of OS, Debian 13 by default and one public IPv6 address. Signing up needs only a username, email and password, plus a bot check and two-factor authentication. The trade-offs are explicit: every VPS is IPv6 only, with no IPv4 and no NAT egress, so IPv4-only services such as GitHub need another route, and the server runs as an isolated container with no custom kernel and no disk encryption.'
steps_en:
- Open neoheberg.fr/fr/prices, find VPS Free and click Commencer gratuitement
- Register with a username, email and password and pass the bot check (no card)
- Create the instance, choosing the OS, hostname, root password and SSH key
- Check your own network has IPv6 before SSHing in; otherwise use Cloudflare Tunnel
- Add the €1.50-a-month dedicated IPv4 from the panel if you need one
source_en: 'NeoHeberg official pricing page, read 2026-12-01 (VPS Free: 0 Coin / €0.00 a month / no bank card; 512MB RAM, 5GB SSD, 25% vCPU, 250GB bandwidth a month, one backup, root with OS choice, public IPv6 included, IPv4 optional at €1.50 a month)'
brand_en: NeoHeberg
---
NeoHeberg 的价格页把 VPS Free 直接标成「Gratuit · 0 Coin · 0,00 € / mois · sans carte bancaire」：512MB 内存、5GB SSD、25% 个 vCPU、每月 250GB 带宽、1 份自动备份，带 root 与系统自选，默认装 Debian 13，配一个公网 IPv6。注册只要用户名、邮箱、密码，另有人机验证与两步验证。它的代价很明确：所有 VPS 都只有 IPv6，没有 IPv4 也没有 NAT 出站，连 GitHub 这类只支持 IPv4 的服务要从别的路线走；跑的是隔离容器，不能换内核、没有磁盘加密。
