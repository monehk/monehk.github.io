---
title: '[全球]ClouDNS免费二级域名：.abrdns.com/.cloud-ip.cc任选，50条记录'
url: cloudns-free-zone-subdomain
category: cloud
link: https://www.cloudns.net/
domain: cloudns.net
brand: ClouDNS
value: 免费二级域名（$0/年）
value_num: 10
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 老牌 DNS 商的 Free Zone：邮箱注册就能免费建 1 个区，建区时从官方下拉列表挑一个免费后缀（近年是 .abrdns.com 与 .cloud-ip.cc），送 50 条记录、每月 50 万次查询、1 条动态 DNS 与邮件转发
regions: '[全球] 保加利亚 ClouDNS；邮箱注册即可'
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
conditions: 邮箱注册即可；免费档 1 个 DNS 区、50 条记录、50 万次查询/月；免费后缀由建区下拉列表决定，不能自选其他后缀；Free Zone 不能改自定义 NS。
steps:
- 到 cloudns.net 用邮箱注册并激活账号
- 进 DNS Hosting 点 create zone，类型选 Free zone
- 填想要的前缀，在下拉列表里选 .abrdns.com 或 .cloud-ip.cc，点 CREATE
- 在区里加 A/CNAME/MX 等记录；动态 IP 就开一条 Dynamic DNS 主机名
risk: 免费后缀由 ClouDNS 决定并会轮换，早年 .cloud-ip.cc 等已多次调整，名字所有权不在你手里；不能接 Cloudflare 或自建 NS，只能用它的单播服务器；50 条记录、50 万次查询对稍大的站不够；老牌但无 SLA，重要业务别只挂这里。
source: cloudns.net 官网 Free DNS 页与 Dynamic DNS 页（2026-12-03 实读：Free Forever 含 1 个 DNS 区、50 条记录、50 万次查询/月、1 条邮件转发、1 个动态 DNS 主机名、4 台单播 DNS）；官方 wiki《Free Zone》（免费主机名从下拉列表选，Free Zone 不能用自定义 NS）；2026-10 中文实测文记录建区下拉仍提供 .abrdns.com 与 .cloud-ip.cc。
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] ClouDNS free subdomain: .abrdns.com or .cloud-ip.cc, 50 records'
value_en: Free subdomain ($0/yr)
highlight_en: 'The Free Zone of a long-running DNS provider: an email signup gets one free zone, and at creation you pick a free suffix from the official dropdown (recently .abrdns.com and .cloud-ip.cc), with 50 records, 500K queries a month, one dynamic DNS hostname and mail forwarding.'
regions_en: '[Global] ClouDNS of Bulgaria; email signup, free zone worldwide'
conditions_en: Email signup; the free tier gives one DNS zone, 50 records and 500K queries a month; the free suffix depends on the dropdown at zone creation and cannot be chosen freely; a Free Zone cannot use custom nameservers.
risk_en: ClouDNS decides the free suffixes and rotates them (the list has changed repeatedly), so the name is not yours; no Cloudflare and no custom nameservers, only its unicast servers; 50 records and 500K queries are not enough for a busy site; long-established but without an SLA, so do not make it the only home of an important site.
body_en: 'ClouDNS calls its free plan a Free Zone: sign up with an email, open DNS Hosting and create zone, choose Free zone, enter a prefix and pick one of the free suffixes in the official dropdown to get a subdomain you can point anywhere (the 2026 list is still .abrdns.com and .cloud-ip.cc). The free tier includes one DNS zone, 50 records, 500,000 queries a month, one dynamic DNS hostname, one mail forward and four unicast nameservers; A, AAAA, CNAME, MX, TXT, SRV and the usual records are supported, with DDNS updates. It is DNS only and hosts no website, so content stays on your own server or GitHub Pages; a Free Zone cannot use custom nameservers, which is why it cannot be moved to Cloudflare.'
steps_en:
- Sign up at cloudns.net with your email and activate the account
- Open DNS Hosting, click create zone and choose the Free zone type
- Enter the prefix you want, pick .abrdns.com or .cloud-ip.cc from the dropdown and click CREATE
- Add A/CNAME/MX records; for a changing IP enable a Dynamic DNS hostname
source_en: 'cloudns.net Free DNS and Dynamic DNS pages (read 2026-12-03: Free Forever includes one DNS zone, 50 records, 500K queries a month, one mail forward, one dynamic DNS hostname and four unicast nameservers); official wiki article "Free Zone" (the free hostname is picked from a dropdown, and custom nameservers are not possible in a Free Zone); an October 2026 hands-on guide still lists .abrdns.com and .cloud-ip.cc in the zone-creation dropdown.'
---
ClouDNS 的免费套餐叫 Free Zone：邮箱注册后在 DNS Hosting → create zone 选 Free zone，填前缀并从官方下拉列表挑一个免费后缀，就得到能直接配解析的二级域名（2026 年实测仍是 .abrdns.com 与 .cloud-ip.cc）。免费档含 1 个 DNS 区、50 条记录、每月 50 万次查询、1 个动态 DNS 主机名与 1 条邮件转发，4 台单播 DNS 服务器，常规记录都能加。它只做解析不提供主机；Free Zone 不能换自定义 NS，所以接不进 Cloudflare。
