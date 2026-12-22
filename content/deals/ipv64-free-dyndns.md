---
title: '[德区]IPv64.net免费DynDNS：19个子域后缀、每账户3个域名'
url: ipv64-free-dyndns
category: cloud
link: https://ipv64.net/dyndns
domain: ipv64.net
brand: IPv64.net
value: 3个免费域名（长期）
value_num: 5
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 德国Prox IT UG运营的免费DynDNS：注册即免费，每账号3个DynDNS域名，可选ipv64.net、ipv64.de、home64.de、nas64.de、vpn64.de等19个后缀；支持DynDNS2、A/AAAA分开更新与IPv6前缀，可用acme.sh/Certbot签Let's Encrypt证书
regions: '[德区] 德国Prox IT UG（Mülheim an der Ruhr）运营，全球可注册；免费版每账号3个DynDNS域名'
kyc_level: none
identity_requirement: email
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 免费注册即用；免费版每账户最多3个DynDNS域名；只提供动态DNS解析，不含建站主机与邮箱；免费二级域名不能直接托管Cloudflare（官方只支持NS记录、未保证可托管）；子域名不能转出；自带域名需自己持有并改NS。
steps:
- 打开 ipv64.net/dyndns 点Register now注册账号（免费、无需卡）
- 在账户里挑后缀与前缀登记DynDNS域名，最多3个
- 复制对应设备的更新URL填进路由器或客户端（FRITZ!Box/Synology/cron等）
- 要HTTPS就在支持DNS Challenge的机器上用acme.sh或Certbot签Let's Encrypt证书
risk: '二级域名所有权在 IPv64.net，额度与后缀随时可能调整；免费二级域名不能直接托管 Cloudflare（实测不可）；3 个域名只够家庭网络；德国小公司运营、无 SLA。'
source_url: https://2libra.com/post/domain-service/iwbArYG
source: IPv64.net官方DynDNS页（2026-11-24实读：免费版3个DynDNS域名、19个后缀、DynDNS2、A/AAAA、ACME支持、Prox IT UG运营、德国托管）+ 2Libra帖（2026-11-23，标注每人可注册3个）
last_verified: '2026-11-24'
verified: true
draft: false
title_en: '[DE] IPv64.net free DynDNS: 3 domains per account across 19 suffixes'
value_en: 3 free domains, long term
highlight_en: 'A free DynDNS run by Germany''s Prox IT UG: registration and use cost nothing, each account gets 3 DynDNS domains under 19 suffixes including ipv64.net, ipv64.de, home64.de, nas64.de and vpn64.de, with DynDNS2, separate A/AAAA updates and IPv6 prefixes, plus Let''s Encrypt through acme.sh or Certbot DNS challenges'
regions_en: '[DE] Operated by Prox IT UG in Mülheim an der Ruhr, Germany; registration open worldwide, with 3 DynDNS domains per account on the free tier'
conditions_en: Free registration is enough; the free tier caps you at 3 DynDNS domains per account; it is DNS only, with no web hosting or mailboxes; free subdomains cannot be hosted on Cloudflare (the service only supports NS records and does not guarantee it works); the subdomains belong to IPv64.net and cannot be transferred out; your own domain needs to stay registered elsewhere with nameservers pointed here.
risk_en: 'IPv64.net owns the subdomain and may change the free allowance and suffixes; free subdomains cannot be hosted on Cloudflare (tested), so the claim that they can needs your own check; three domains only suit a home network or self-hosted service; a small German company runs it with no SLA.'
body_en: IPv64.net is a free DynDNS service from Germany's Prox IT UG. Registration and use cost nothing, and the free tier allows 3 DynDNS domains per account under 19 suffixes such as ipv64.net, ipv64.de, home64.de, nas64.de and vpn64.de. It speaks DynDNS2, updates A and AAAA records together or separately, supports IPv6 prefixes and ignores the shared IPv4 behind DS-Lite or CGNAT. Ready-made update URLs exist for FRITZ!Box, Speedport, UniFi, MikroTik, OPNsense, Synology and a Linux cron job. You can issue Let's Encrypt certificates through the DNS challenge with acme.sh or Certbot, and the DNS servers sit behind load balancers with DDoS protection and failover. You can also point your own domain's nameservers here to manage records, though IPv64 is not a registrar.
steps_en:
- Open ipv64.net/dyndns and click Register now (free, no card)
- Pick a suffix and prefix in your account and register up to 3 DynDNS domains
- Copy the device-specific update URL into your router or client (FRITZ!Box, Synology, cron and others)
- For HTTPS, issue a Let's Encrypt certificate via the DNS challenge with acme.sh or Certbot on a machine you control
source_en: 'IPv64.net''s official DynDNS page (read 24 November 2026: 3 DynDNS domains on the free tier, 19 suffixes, DynDNS2, A/AAAA, ACME support, run by Prox IT UG in Germany) + a 2Libra post (23 November 2026) noting the 3-domain limit'
---
IPv64.net是德国Prox IT UG提供的免费DynDNS：注册完全免费，免费版每账户可用3个DynDNS域名，可在19个后缀下取名（ipv64.net、ipv64.de、home64.de、nas64.de、vpn64.de等）。支持DynDNS2协议，A与AAAA记录可同时或分开更新、支持IPv6前缀，DS-Lite/CGNAT后面可忽略共享IPv4；FRITZ!Box、Speedport、UniFi、MikroTik、OPNsense、Synology与Linux cron都有现成更新URL。可用acme.sh/Certbot的DNS Challenge签Let's Encrypt证书，DNS服务器带负载均衡、DDoS防护与故障切换。也可把自己的域名NS指过来统一管记录（它不是注册商）。
