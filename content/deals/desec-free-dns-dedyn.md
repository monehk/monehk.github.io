---
title: '[德区]deSEC免费DNS托管：DNSSEC/API，.dedyn.io已暂停注册'
url: desec-free-dns-dedyn
category: cloud
link: https://desec.io/
domain: desec.io
brand: deSEC
value: 免费DNS托管（$0/年）
value_num: 8
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 柏林非营利组织运营的免费权威 DNS：每个域名强制 DNSSEC、全球 Anycast、REST API 与 certbot/Terraform 集成，无付费档、记录不按条收费；但原免费二级域名 .dedyn.io 已官方暂停注册，现在只能托管自有域名
regions: '[德区] 德国柏林公益组织；自有域名全球可用'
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
conditions: 需自有域名并能改 NS、在注册商提交 DS 记录；域名必须启用 DNSSEC 并安全委派，否则会收到删除警告；.dedyn.io 已暂停注册；API 有速率限制。
steps:
- 在 desec.io 用邮箱创建账号（选 Managed domain，不要选已置灰的 dynDNS）
- 添加域名，把注册商处的 NS 改成 ns1.desec.io 与 ns2.desec.org
- 按后台给出的 DS 记录到注册商提交，等委派状态变成 Secure
- 在网页或 REST API 里加解析记录；要证书就用 certbot 的 deSEC 插件走 DNS-01
risk: 它本身就是权威 DNS，接不了 Cloudflare 这类外部解析商；不启用 DNSSEC 的域名会被要求整改甚至删除；.dedyn.io 暂停期间新用户拿不到免费二级域名，别再按旧教程去注册；非营利项目无 SLA，支持靠社区与邮件；记录不按条收费但 API 有速率限制。
source: desec.io 首页与 FAQ（2026-12-03 实读：首页公告“.dedyn.io registration is now suspended until further notice. Do NOT email us for exceptions”、注册页 dynDNS 选项置灰、FAQ 写明 dedyn.io 暂停后无法自行重建；免费无付费档、强制 DNSSEC、Anycast、REST API、2FA、域名额度随安全委派数量增长）；desec.readthedocs.io 的 Domain Management（dedyn.io 每账户限 1 个、超额返回 403）。
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[DE] deSEC free DNS hosting: DNSSEC and API, .dedyn.io signups suspended'
value_en: Free DNS hosting ($0/yr)
highlight_en: 'Free authoritative DNS from a Berlin non-profit: every zone is signed with DNSSEC, served from a global anycast network, with a REST API plus certbot and Terraform integrations, no paid tier and no per-record billing; the free .dedyn.io subdomain, however, is officially closed to new signups, so today it hosts domains you already own.'
regions_en: '[DE] deSEC e.V. in Berlin; own-domain hosting worldwide'
conditions_en: You need your own domain, access to change its nameservers and the ability to publish DS records at the registrar; the domain must use DNSSEC and be securely delegated or it gets a deletion warning; .dedyn.io signups are suspended; the API is rate limited.
risk_en: deSEC is the authoritative DNS itself, so it cannot be combined with an external provider such as Cloudflare; domains without DNSSEC are asked to fix it or risk deletion; while .dedyn.io is suspended new users cannot get a free subdomain, so ignore older tutorials; a non-profit has no SLA and support is by email; records are not billed but the API is rate limited.
body_en: deSEC is a free authoritative DNS service run by deSEC e.V., a Berlin non-profit funded by donations and grants, with no paid plan. Point your domain at ns1.desec.io and ns2.desec.org, publish the DS records at your registrar, and it is hosted; every zone is DNSSEC-signed, answered by a global anycast network, with changes live in seconds. It covers A, AAAA, CNAME, MX, TXT, SRV, TLSA, HTTPS/SVCB, CDS and CDNSKEY, offers a REST API, Terraform and certbot/acme.sh/lego integrations and TOTP two-factor login. A free account can host a limited number of domains, starting at one, and support can raise the cap for a legitimate use; records are not billed per entry. Note the free .dedyn.io subdomain it used to give away is suspended until further notice after a spike of abusive registrations, and support will not make exceptions.
steps_en:
- Create an account at desec.io with your email (choose Managed domain, not the greyed-out dynDNS option)
- Add the domain and change its nameservers at the registrar to ns1.desec.io and ns2.desec.org
- Publish the DS records deSEC shows at your registrar and wait for the delegation state to read Secure
- Add records in the web UI or REST API; for certificates use the certbot deSEC plugin with DNS-01
source_en: 'desec.io home page and FAQ (read 2026-12-03: homepage notice ".dedyn.io registration is now suspended until further notice. Do NOT email us for exceptions.", the dynDNS radio greyed out on the signup page, the FAQ saying a suspended dedyn.io name cannot be recreated; free with no paid plan, mandatory DNSSEC, anycast, REST API, 2FA, domain quota growing with secure delegations); desec.readthedocs.io Domain Management (one dedyn.io domain per account, 403 when the domain limit is reached).'
---
deSEC 是柏林非营利组织 deSEC e.V. 运营的免费权威 DNS，没有付费档。把自有域名的 NS 改成 ns1.desec.io 与 ns2.desec.org，再到注册商提交 DS 记录即可托管；所有区强制 DNSSEC，全球 Anycast 解析，改动数秒生效。记录类型覆盖 A、AAAA、CNAME、MX、TXT、SRV、TLSA、HTTPS/SVCB 等，提供 REST API、Terraform 与 certbot 集成、TOTP 两步验证；免费账户的域名额度有上限、起步 1 个，要更多得联系支持。注意：原先免费送的 .dedyn.io 已暂停注册，官方公告写明 until further notice 且不受理邮件例外。
