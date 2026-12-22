---
title: '[全球]dynv6免费动态DNS：dynv6.net等后缀，IPv4/IPv6双栈更新'
url: dynv6-free-dynamic-dns
category: cloud
link: https://dynv6.com/
domain: dynv6.com
brand: dynv6
value: 免费动态DNS（$0/年）
value_num: 6
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 老牌免费 DynDNS：注册即送 dynv6.net、v6.army、v6.navy、v6.rocks 等后缀的主机名，A/AAAA 与 IPv6 前缀都能自动更新，支持 REST、DynDNS2、SSH、TSIG 多种更新方式，也能把自有域名 NS 委派过来
regions: '[全球] 免费主机名全球可用；自有域名可NS委派'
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
conditions: 邮箱注册；免费主机名只能用官方后缀，不能自带后缀；免费主机名不能改 NS 接 Cloudflare；自有域名需自己持有并改 NS 委派；无 SLA。
steps:
- 到 dynv6.com 注册账号（邮箱即可，免费）
- 新建 zone，挑一个官方免费后缀与前缀，得到 名字.dynv6.net 这类主机名
- 生成 token，把 Update API 或 DynDNS 地址填进路由器/NAS/服务器脚本
- 要 IPv6 前缀就传 ipv6prefix 参数；要证书可用 lego 等走 DNS-01
risk: '免费主机名所有权在 dynv6，后缀与额度可能调整；不能接 Cloudflare，只能用它的解析，官方明确无 SLA；更新凭 token，泄露要立刻重置；不活跃账户可能被删除。'
source: dynv6.com 首页与 API 文档（2026-12-03 实读：免费主机名或委派自有域名、官网列出 dynv6.net/v6.army/v6.navy/v6.rocks 等后缀、REST/DynDNS/Update API/SSH/TSIG、可更新 IPv6 前缀与 Webhook、明确不提供企业级防护与 SLA）；2026-12-12 复核：首页仍写 Free for everyone（免费主机名或委派自有域名）；Update API 用 HTTP GET 同时可改 IPv4/IPv6 与前缀，DynDNS API 供路由器等标准 DDNS 客户端用（官方注明只能改 IPv4）；服务条款（2026-10-21 版）写明不活跃账户可能被删除，尤其 IP 不经常变化的
last_verified: '2026-12-12'
verified: true
draft: false
title_en: '[Global] dynv6: Free Dynamic DNS, Subdomains & Setup'
meta_desc_en: 'dynv6 (dynv6.com) is a free dynamic DNS service: email signup, a free subdomain under dynv6.net or v6.army, IPv4/IPv6 updates by URL, IPv4 via DDNS clients.'
value_en: Free dynamic DNS ($0/yr)
highlight_en: 'A long-running free DynDNS: register and pick a hostname under dynv6.net, v6.army, v6.navy, v6.rocks and other suffixes, update A/AAAA and the IPv6 prefix automatically through REST, DynDNS2, SSH or TSIG, or delegate your own domain to it.'
regions_en: '[Global] Free hostnames worldwide; own domains by NS delegation'
conditions_en: Email signup; free hostnames use the official suffixes only; a free hostname cannot change nameservers to Cloudflare; your own domain must be delegated by NS; no SLA.
risk_en: 'dynv6 owns the free hostname and may change suffixes and limits; it cannot be pointed at Cloudflare and only its own resolution works, with no SLA; updates use a token that must be reset if leaked; inactive accounts may be deleted.'
body_en: 'dynv6 is a free dynamic DNS service that has been running for years: register and pick a free hostname under dynv6.net, v6.army, v6.navy, v6.rocks or the other listed suffixes, then point your home connection or VPS at it. Updates are flexible: a REST API, the dyn.com-compatible DynDNS endpoint, a dedicated Update API that changes IPv4, IPv6 and the IPv6 prefix together, SSH public-key login and RFC2136/TSIG, plus ready-made scripts for routers and NAS boxes and webhooks when the IP changes. You can also delegate a domain you own to dynv6 by pointing its nameservers there. The site states it does not offer enterprise-grade DDoS protection or an SLA, so keep critical services elsewhere.'
steps_en:
- Register at dynv6.com with an email address (free)
- Create a zone, pick an official free suffix and prefix to get a name such as yourname.dynv6.net
- Generate a token and put the Update API or DynDNS URL into your router, NAS or server script
- Pass ipv6prefix to update the IPv6 prefix; use lego or similar for DNS-01 certificates
source_en: 'dynv6.com home page and API docs (read 2026-12-03: free hostname or delegate your own domain, listed suffixes including dynv6.net/v6.army/v6.navy/v6.rocks, REST/DynDNS/Update API/SSH/TSIG, IPv6 prefix and webhook updates, and the explicit note that it offers no enterprise-grade DDoS protection or SLA). Re-read 2026-12-12: the home page still says free for everyone; the Update API takes an HTTP GET that can change IPv4, IPv6 and the IPv6 prefix, the DynDNS API serves standard DDNS clients such as routers but only updates IPv4; the terms of service (October 21, 2026) say inactive accounts may be deleted.'
---
dynv6 是做了多年的免费动态 DNS：注册后挑一个免费主机名（官网列出 dynv6.net、v6.army、v6.navy、v6.rocks 等后缀），把家里宽带或 VPS 的动态 IPv4/IPv6 指过去。更新方式很全：REST API、dyn.com 兼容的 DynDNS 接口、能同时改 IPv4/IPv6 与前缀的 Update API、SSH 公钥、RFC2136/TSIG，还有给路由器与 NAS 的现成脚本，IP 变化可触发 Webhook。也支持把自有域名 NS 委派过来统一解析。官方明说不提供企业级 DDoS 防护与 SLA。
