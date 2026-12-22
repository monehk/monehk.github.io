---
title: '[全球]FreeDNS免费域名转永久：16个后缀零续费、已进PSL，可自改NS（kz.ci/pvf.cc/us.ci等）'
url: freedns-my-free-domains-permanent
category: cloud
link: https://freedns.my/
domain: freedns.my
brand: FreeDNS.my
value: 永久免费（≈$10/年域名费）
value_num: 10
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 注册免费、续费也免费、页面不插广告：kz.ci、pvf.cc、xyz.ci、us.ci、nl0.net 等16个后缀任选，人工审核约几天，进 PSL 的后缀还能直接改成自己的 NS
regions: '[全球] 无地区限制；人工审核（通常数天），需自备要指向的 IPv4/IPv6 地址'
kyc_level: none
identity_requirement: email
residency_requirement: none
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 申请要填要指向的 IPv4/IPv6 记录，人工审核可能被拒；不支持任意 NS（仅 PSL 后缀可自定 NS），其余由注册局代答；子域与记录改动需人工复核；上游 cc/ci 注册局政策变化会影响后缀。
steps:
- 打开 freedns.my/request.php，选后缀（推荐已进 PSL 的 us.ci 或 pvf.cc）
- 填域名、要指向的 IPv4/IPv6 与邮箱提交，等待人工审核（数天）
- 通过后在 manage 页加子域与 CNAME/TXT，PSL 后缀可改自己的 NS
- 把域名接到 Cloudflare 等解析或直接指向服务器
risk: 二级域名依赖上游注册局，cc/ci 这类小后缀历史上被回收的先例不少；人工审核与记录复核都是单人运维，响应可能慢；不适合放重要业务或用于收发邮件；免费服务与「永久」承诺随时可能改口，重要站点仍建议自有付费域名。
source_url: https://www.nodeloc.com/t/118945
source: freedns.my 官网（2026-11-26 实读：16个后缀列表、免费含续费、无广告、A/AAAA/CNAME/TXT、PSL 区可自定 NS、12,108 个已生效、人工审核数天）+ NodeLoc 2026-11-23 帖（为庆祝 pvf.cc / kz.ci / xyz.ci 进 PSL 改为永久注册，老域名已自动转永久；运营者回复每账号域名数不限）
last_verified: '2026-11-26'
verified: true
draft: false
title_en: '[Global] FreeDNS now registers free domains permanently: 16 zones with no renewal fee, listed in the PSL, custom NS allowed (kz.ci, pvf.cc, us.ci and more)'
value_en: Free forever (about $10 a year in domain fees saved)
highlight_en: 'Registration is free, renewal is free and no ads are inserted: pick from 16 zones such as kz.ci, pvf.cc, xyz.ci, us.ci and nl0.net, get manual review within a few days, and point PSL zones at your own name servers'
regions_en: '[Global] No regional restriction; manual review usually takes a few days and you must supply the IPv4/IPv6 addresses the name should point to'
conditions_en: The request needs the IPv4/IPv6 records to publish and a human may reject it; custom name servers work only for PSL zones, since the registry answers for the rest; sub-name and record changes are reviewed manually; upstream cc/ci registry policy changes can affect a zone.
risk_en: These are second-level names that depend on upstream registries, and small cc/ci suffixes have been reclaimed before; review and record checks are run by a very small team, so responses can be slow; do not use them for important services or mail; a free service promising permanence can change its mind, so keep a paid domain for anything that matters.
body_en: 'freedns.my runs its own free registry: 16 zones are open for requests, kz.ci, pvf.cc, xyz.ci, nl0.net, vc.ci, asia.ci, us.ci, de5.net, ddns.ge, l.cd, cc.cd, cn.mt, new.tg, ccwu.cc, bbroot.com and bot.cd. Registration and renewal are both free, no advertising is inserted, and the source is open. Give the A/AAAA records the name should publish and a human reviews the request, usually within a few days; once active you can add sub-names such as www plus CNAME and TXT records yourself, each change reviewed by an operator. For zones on the Public Suffix List such as us.ci and de5.net you can point the name at your own name servers and the change applies immediately. The operator says there is no per-account limit and 12,108 names are currently active.'
steps_en:
- Open freedns.my/request.php and pick a zone, preferably a PSL one such as us.ci or pvf.cc
- Fill in the name, the IPv4/IPv6 it should point to and your email, then wait for manual review (a few days)
- Once approved, add sub-names and CNAME/TXT records on the manage page; PSL zones can switch to your own NS
- Point the domain at Cloudflare or directly at your server
source_en: freedns.my official site read 2026-11-26 (16 open zones, free including renewals, no ads, A/AAAA/CNAME/TXT, custom NS for PSL zones, 12,108 active names, manual review within days) + the NodeLoc post of 2026-11-23 (registrations made permanent to celebrate pvf.cc, kz.ci and xyz.ci joining the PSL, earlier names switched automatically, operator says no per-account limit)
brand_en: FreeDNS.my
---
freedns.my 是自建免费域名注册局：kz.ci、pvf.cc、xyz.ci、nl0.net、vc.ci、asia.ci、us.ci、de5.net、ddns.ge、l.cd、cc.cd、cn.mt、new.tg、ccwu.cc、bbroot.com、bot.cd 共16个后缀可申请，注册费与续费都是0、页面不插广告，源码开源。申请时填好要指向的 A/AAAA 记录，人工审核通常几天；通过后可自行加 www 等子域与 CNAME、TXT，改动由运营者复核。us.ci、de5.net 等已进公共后缀列表（PSL）的区，可直接把 NS 指向自己的解析商、即时生效。站方称单个账号域名数量不限，现有12,108个已生效域名。
