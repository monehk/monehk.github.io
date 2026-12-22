---
title: '[全球]Hurricane Electric免费DNS＋IPv6隧道：多域名托管与/48前缀'
url: he-net-free-dns-ipv6-tunnel
category: cloud
link: https://dns.he.net/
domain: he.net
brand: Hurricane Electric
value: 免费DNS＋/48 IPv6（$0/年）
value_num: 10
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 老牌骨干网运营商的两项免费服务合成一条：dns.he.net 免费托管多个域名（双栈、ALIAS/CAA/SRV/PTR、从属 DNS、Let's Encrypt 动态 TXT），tunnelbroker.net 免费发 IPv6 隧道与 /48 前缀，节点含香港、新加坡、东京
regions: '[全球] 免费 HE 账号；隧道节点遍布全球'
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
conditions: 需注册免费 HE 账号（tunnelbroker 或 IPv6 认证账号）；隧道要求本端有公网 IPv4 且能被 ICMP Ping 通；托管 DNS 需自有域名并改 NS；不支持 DNSSEC。
steps:
- 到 tunnelbroker.net 注册 HE 账号（免费，密码会邮件发给你）
- 登录 dns.he.net，添加自有域名并按提示到注册商把 NS 改为 HE 的服务器
- 要 IPv6 就回 tunnelbroker.net 点 Create Regular Tunnel，填公网 IPv4、选离你近的节点
- 按生成的示例配置路由器/服务器，隧道起来后申请 /48 前缀；Let's Encrypt 用 Dynamic TXT 做 DNS-01
risk: dns.he.net 至今没有 DNSSEC，介意安全性的别把关键域名放这；隧道依赖协议 41 与 ICMP，很多 NAT/防火墙/运营商不放行，家宽可能建不起来；免费服务无 SLA，HE 可随时调整；界面老旧，配置要自己看文档。
source: dns.he.net 首页（2026-12-03 实读：免费托管 DNS、多域名、双栈、A/AAAA/ALIAS/CNAME/CAA/MX/NS/TXT/SRV/SSHFP/SPF/PTR、Slave 支持、Dynamic TXT for Let's Encrypt、DNSSEC 仍为 Upcoming）；tunnelbroker.net 首页（免费 6in4 隧道、隧道起来后可申请自己的 /48、节点含香港/新加坡/东京/法兰克福/伦敦等）；HE 论坛与 2026 年教程核对建隧道要求公网 IPv4 且可被 ICMP Ping。
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] Hurricane Electric free DNS plus IPv6 tunnel: many domains and a /48'
value_en: Free DNS + /48 IPv6 ($0/yr)
highlight_en: 'Two free services from a Tier 1 carrier in one entry: dns.he.net hosts several domains (dual stack, ALIAS/CAA/SRV/PTR, slave DNS, dynamic TXT for Let''s Encrypt), while tunnelbroker.net hands out a free IPv6 tunnel and /48 prefix with nodes in Hong Kong, Singapore and Tokyo.'
regions_en: '[Global] Free HE account; tunnel nodes worldwide'
conditions_en: A free HE account (tunnelbroker or IPv6 certification account); the tunnel needs a public IPv4 address that answers ICMP ping; hosted DNS needs your own domain with nameservers changed; no DNSSEC.
risk_en: dns.he.net still has no DNSSEC, so keep security-sensitive domains elsewhere; the tunnel relies on protocol 41 and ICMP, which many NATs, firewalls and ISPs block, so home connections may not work; a free service has no SLA and HE can change it; the interface is old, so read the docs before configuring.
body_en: 'Hurricane Electric is a Tier 1 backbone carrier and gives away two things. First, dns.he.net hosted DNS: one account can hold multiple domains, answered over IPv4 and IPv6, with A, AAAA, ALIAS, CNAME, CAA, MX, NS, TXT, SRV, SSHFP, SPF and PTR records, reverse zones and slave DNS, plus Dynamic TXT for Let''s Encrypt DNS-01; the gap is DNSSEC, which the site still lists as upcoming. Second, a 6in4 tunnel from tunnelbroker.net: if your host has a public IPv4 address that answers ICMP ping, you can create a tunnel, then request your own /48 IPv6 prefix; nodes include Hong Kong, Singapore, Tokyo, Frankfurt and London, and both routers and servers can be configured.'
steps_en:
- Register a free HE account at tunnelbroker.net (the password arrives by email)
- Sign in to dns.he.net, add your domain and change its nameservers at the registrar as instructed
- For IPv6, go back to tunnelbroker.net, click Create Regular Tunnel, enter your public IPv4 and pick a nearby node
- Apply the generated configuration on your router or server, then request the /48 once the tunnel is up; use Dynamic TXT for Let's Encrypt DNS-01
source_en: 'dns.he.net home page (read 2026-12-03: free hosted DNS, multiple domains, dual stack, A/AAAA/ALIAS/CNAME/CAA/MX/NS/TXT/SRV/SSHFP/SPF/PTR, slave support, Dynamic TXT for Let''s Encrypt, DNSSEC still upcoming); tunnelbroker.net home page (free 6in4 tunnel, own /48 prefix once the tunnel is up, nodes including Hong Kong, Singapore, Tokyo), with HE forum posts and 2026 guides confirming the public, ICMP-pingable IPv4 requirement.'
---
HE 是 Tier 1 骨干网运营商，免费给两类东西。一是 dns.he.net 托管 DNS：一个账号可放多个域名，IPv4/IPv6 双栈，支持 A、AAAA、ALIAS、CNAME、CAA、MX、NS、TXT、SRV、SSHFP、SPF、PTR、反向区与从属 DNS，还有 Dynamic TXT 给 Let's Encrypt 做 DNS-01；缺点是没有 DNSSEC，官网仍写探索中。二是 tunnelbroker.net 的 6in4 隧道：主机有公网 IPv4 且能被 ICMP Ping 通就能建，隧道起来后可申请自己的 /48 前缀，节点含香港、新加坡、东京、法兰克福、伦敦。
