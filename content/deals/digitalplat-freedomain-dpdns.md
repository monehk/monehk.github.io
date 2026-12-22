---
title: '[全球]DigitalPlat FreeDomain免费域名：.dpdns.org/.qzz.io免注册费，可接Cloudflare'
url: digitalplat-freedomain-dpdns
category: cloud
link: https://dash.domain.digitalplat.org/
domain: digitalplat.org
brand: DigitalPlat
value: 免费二级域名（约 $10/年）
value_num: 10
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 非营利项目 DigitalPlat 免费给二级域名：.dpdns.org、.qzz.io、.qd.je 等后缀注册与续期都免费，NS 可委派给 Cloudflare 自己管 DNS；注册需真实 WHOIS 信息 + GitHub 认证，默认每个账号 1 个域名
regions: '[全球] 网页端注册（dash.domain.digitalplat.org），DNS可交给Cloudflare'
kyc_level: none
start: ''
end: ''
conditions: 需注册DigitalPlat账号并填真实WHOIS信息、完成GitHub认证KYC；默认每账号1个免费域名，额度与后缀可用性以Dashboard为准；必须填外部权威NS（如Cloudflare两条NS）；注册与续期免费，续期窗口为到期前180天内；禁止钓鱼、垃圾邮件等滥用。
steps:
- 在 Cloudflare 添加想申请的完整域名（如 myname.dpdns.org），记下分配的两条 NS
- 到 dash.domain.digitalplat.org 注册账号，填真实姓名、邮箱、电话与地址并完成 GitHub 认证
- 在 Domain Registration 里输入前缀、选 .dpdns.org 等后缀、填 Cloudflare 的 NS 并提交
- NS 生效后在 Cloudflare 加 A / CNAME 记录指向你的站；到期前 180 天内回 Dashboard 免费续期
risk: 免费不等于永久：后缀、额度、续期规则都可能变，运营方也可能调整；免费后缀信誉低，邮件与广告联盟审核更难；WHOIS 需真实信息，默认可能公开；DNS 交给第三方（Cloudflare）时解析故障要自己排查；不宜作为商业主域名或唯一入口。
source: DigitalPlat FreeDomain 官方注册面板与官方 FAQ（2026-11-21 核验：免费后缀清单、每账号 1 个域名、Star 非必需、支持自带 DNS）+ GitHub DigitalPlatDev/FreeDomain 文档 + 硅基铁匠 / China-ChatGPT / SEUS 社区教程（2026 年）
last_verified: '2026-11-21'
verified: true
draft: false
title_en: '[Global] DigitalPlat FreeDomain: free .dpdns.org and .qzz.io names, ready for Cloudflare'
value_en: Free subdomain
highlight_en: 'The non-profit DigitalPlat gives away second-level domains: .dpdns.org, .qzz.io and .qd.je cost nothing to register or renew, and you delegate the NS records to Cloudflare to run DNS yourself; registration needs real WHOIS details and GitHub verification, with one domain per account by default'
regions_en: '[Global] Register on the web at dash.domain.digitalplat.org; DNS can live at Cloudflare'
conditions_en: A DigitalPlat account with genuine WHOIS details and GitHub KYC; one free domain per account by default, with allowances and suffix availability per the dashboard; external nameservers such as Cloudflare's two are required; free registration and renewal, within 180 days of expiry; phishing, spam and other abuse get domains reclaimed.
risk_en: 'Free does not mean permanent: suffixes, quotas and renewal rules can change and the operator can adjust them; free suffixes carry low reputation, so mail and ad network reviews are harder; WHOIS needs real details and may be public; DNS control sits with a third party such as Cloudflare, so outages are yours to debug; not suitable as a commercial primary domain or sole entry point.'
body_en: An open-source (AGPL-3.0) free public domain service with a GitHub repository in the hundreds of thousands of stars; its README claims over 500,000 domains registered. Registration and renewal are both free rather than just the first year, with suffixes currently .dpdns.org, .us.kg, .qzz.io, .xx.kg and .qd.je. It only registers names and delegates nameservers (bring your own DNS), so A, AAAA, CNAME, TXT and MX records stay at Cloudflare or your own authoritative DNS. The usual flow is adding the full domain at Cloudflare for two nameservers, then entering the prefix, suffix and nameservers in the dashboard, accepting the policy and, once active, adding records. Registration needs real name, email, phone and postal address (WHOIS may be public by default, with privacy available) and GitHub-based KYC; one domain per account by default; renew within 180 days of expiry at no charge.
steps_en:
- Add the full domain you want, such as myname.dpdns.org, in Cloudflare and note the two name servers it assigns
- Register at dash.domain.digitalplat.org with your real name, email, phone and address, and complete GitHub verification
- Under Domain Registration enter the prefix, choose a suffix such as .dpdns.org, paste Cloudflare's name servers and submit
- After the NS delegation goes live add A or CNAME records in Cloudflare, and renew free in the dashboard within 180 days of expiry
source_en: 'DigitalPlat FreeDomain official dashboard and FAQ (checked 21 November 2026: free suffix list, one domain per account, starring not required, bring your own DNS) + DigitalPlatDev/FreeDomain docs on GitHub + community guides from Dorabc, China-ChatGPT and SEUS (2026)'
brand_en: DigitalPlat
---
开源（AGPL-3.0）免费公共域名服务，GitHub十几万star、README称已注册50多万个域名；不是「首年免费」而是注册免费、续期也免费，后缀当前列.dpdns.org、.us.kg、.qzz.io、.xx.kg、.qd.je。它只做名称注册与NS委派（Bring Your Own DNS），A/AAAA/CNAME/TXT/MX仍在Cloudflare或自己的权威DNS配。典型流程：先在Cloudflare添加完整域名拿两条NS，再到Dashboard填前缀、选后缀、填NS、确认政策提交，生效后加解析。注册需填真实姓名、邮箱、电话、联系地址（WHOIS默认可能公开，后台可开隐私保护），并完成GitHub认证式KYC；默认每账号1个域名；续期在到期前180天内操作、免费。
