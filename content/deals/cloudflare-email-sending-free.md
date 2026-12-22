---
title: '[全球]Cloudflare Email Sending免费：Workers免费计划可向已验证地址发信（11/24起）'
url: cloudflare-email-sending-free
category: cloud
link: https://developers.cloudflare.com/email-service/platform/pricing/
domain: cloudflare.com
brand: Cloudflare
value: 免费（已验证地址不限量）
value_num: 0
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: Workers Free 计划也能用 Email Sending：接入发信域名后，用 Workers 绑定、REST API 或 SMTP 向账号内已验证的目的地址免费发信，不计月配额与每日上限；只有发往任意地址才需升级 Paid
regions: '[全球] Cloudflare 账号 + 已接入 Workers 的域名；已验证地址收信不限地区'
kyc_level: none
start: '2026-11-24'
end: ''
conditions: 免费计划只能发到账号内已验证的目的地址；to/cc/bcc 中任一地址未验证，整封邮件被拒（E_RECIPIENT_PLAN_RESTRICTED / 403 / 550 5.7.1）；发任意收件人需 Workers Paid。
steps:
- 注册 Cloudflare 并把发信域名接入 Email Service
- 在目的地地址列表里验证自己的收件邮箱
- 用 Workers 绑定 env.EMAIL.send()、REST API 或 SMTP 发信
- 需要发给任意用户时升级 Workers Paid
risk: 只能发给自己账号验证过的地址，做面向用户的注册信/通知需升级付费；免费层无投递 SLA；Cloudflare 条款禁止滥发，违规封号；同一封邮件有一个未验证收件人就整封失败。
source_url: https://developers.cloudflare.com/changelog/post/2026-11-24-email-sending-workers-free/
source: Cloudflare 官方 changelog（2026-11-24：Workers Free 可向已验证目的地址发信，免费且不计配额/日限额）+ Email Service 定价页（2026-11-27 实读：Free 仅限已验证地址，Paid 含 3,000 封/月、$0.35/千封）
last_verified: '2026-11-27'
verified: true
draft: false
title_en: '[Global] Cloudflare Email Sending is free on the Workers Free plan for verified addresses (from 24 November)'
value_en: Free (unlimited to verified addresses)
highlight_en: 'Email Sending now works on Workers Free: after onboarding a sending domain, send to verified destination addresses in your account via the Workers binding, REST API or SMTP, free and outside the monthly quota and daily limit; only sending to arbitrary recipients needs Workers Paid'
regions_en: '[Global] A Cloudflare account and a domain on Workers; verified recipients can be anywhere'
conditions_en: On the free plan only verified destination addresses in the account receive mail; one unverified address in to/cc/bcc rejects the whole message (E_RECIPIENT_PLAN_RESTRICTED / 403 / 550 5.7.1); arbitrary recipients need Workers Paid.
risk_en: Only addresses you verified can receive mail, so user-facing notifications need a paid plan; no delivery SLA on the free tier; Cloudflare forbids bulk spam and suspends abusers; one unverified recipient fails the whole message.
body_en: 'Since 24 November 2026 Email Sending is available on the Workers Free plan: onboard a sending domain to Email Service, then send to verified destination addresses in your account through the Workers binding, REST API or SMTP for alerts, reports and notifications without paying or adding a card. Sends to verified addresses are free on every plan and do not count toward the monthly quota or daily limit; sending to unverified recipients requires Workers Paid (3,000 emails a month included, then $0.35 per 1,000).'
steps_en:
- Register with Cloudflare and onboard a sending domain to Email Service
- Verify your own destination addresses in the account
- Send with env.EMAIL.send() in a Worker, the REST API or SMTP
- Upgrade to Workers Paid when you need to email any user
source_en: Cloudflare official changelog (2026-11-24) + Email Service pricing page (read 2026-11-27)
---
Cloudflare Email Sending 自 2026-11-24 起在 Workers Free 计划开放：把发信域名接入 Email Service，就能用 Workers 绑定、REST API 或 SMTP 给账号内已验证的目的地址发信，做告警、报表、通知都不用付费、也不用绑卡。发往已验证地址在所有计划都免费，不计入每月配额与每日上限；要给未验证的任意地址发信才需升级 Workers Paid（每月含 3,000 封，超出 $0.35/千封）。
