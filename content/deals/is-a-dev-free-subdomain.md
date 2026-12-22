---
title: '[全球]is-a.dev免费二级域名：GitHub提PR审核，可托管Cloudflare'
url: is-a-dev-free-subdomain
category: cloud
link: https://is-a.dev/
domain: is-a.dev
brand: is-a.dev
value: 免费二级域名（$0/年）
value_num: 10
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: Cloudflare Project Alexandria 赞助、已进 PSL 的公益后缀：A/AAAA/CNAME/MX/TXT/SRV 等记录任填，fork 仓库提 JSON PR 合并后几分钟生效，可开 Cloudflare 智能体；根级名字仅限开发作品集与非商业软件项目
regions: '[全球] GitHub账号即可，任意地区；人工审核'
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
conditions: 需 GitHub 账号并会手写 JSON；根级子域限开发作品集/软件项目；NS 记录只特批，持有满 30 天的老用户才可能获批，一般用 A/CNAME；PR 勿用 AI 生成，否则被拒；审核时间不定。
steps:
- 登录 GitHub，fork is-a-dev/register 仓库
- 在 domains/ 下新建 名字.json，填 owner.username 与要用的 records（网页站一般写 CNAME）
- 提交 PR，按维护者意见改到合并（别用 AI 代写，容易格式出错被拒）
- 合并后几分钟解析生效，去托管平台绑定域名并按需开 HTTPS
risk: 审核由志愿者处理，可能等几天甚至两周；根级名字用途受限，商业站与个人博客会被要求改成嵌套子域；NS 委派基本不批，想整套自管 DNS 只能走 A/CNAME；免费后缀信誉一般，不适合当主站或收发重要邮件；项目改政策或停摆时域名可能失效。
source: 'is-a.dev 官网与 is-a-dev/register README（2026-12-03 实读：fork+JSON PR、合并后几分钟生效、Project Alexandria 赞助 DNS、另有 .is-a.bot）；docs.is-a.dev 的 FAQ 与 Domain Structure（支持 A/AAAA/CAA/CNAME/DS/MX/NS/SRV/TLSA/TXT/URL、"proxied": true、根级子域限于开发作品集、NS 仅特批且新用户满 30 天才可能获批、审核 24–72 小时偶达 2 周）；publicsuffix.org 官方名单核对 is-a.dev 已列入 PSL。'
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] is-a.dev free subdomain: JSON pull request, Cloudflare-ready'
value_en: Free subdomain ($0/yr)
highlight_en: 'A public suffix backed by Cloudflare Project Alexandria and already on the PSL: add A/AAAA/CNAME/MX/TXT/SRV records through a JSON pull request, live minutes after merge, optionally proxied by Cloudflare; root names are only for developer portfolios and non-commercial software projects.'
regions_en: '[Global] Any region with a GitHub account; manual review'
conditions_en: A GitHub account and a hand-written JSON file; root subdomains only for portfolios or software projects; NS records are case-by-case and a user must hold a subdomain for 30 days first, so most people use A/CNAME; do not generate the request with AI; review time varies.
risk_en: Volunteers review pull requests, so it can take days or up to two weeks; root names are use-restricted and commercial sites or blogs are pushed to nested names; NS delegation is rarely approved, so you cannot manage the whole zone elsewhere; free suffixes carry little reputation, so do not use one for a main site or important email; the project can change policy or stop.
body_en: 'is-a.dev has handed out free subdomains since 2020, with DNS sponsored by Cloudflare Project Alexandria; the suffix is on the Public Suffix List. To register, fork is-a-dev/register on GitHub, add a JSON file under domains/ with an owner and your records, and open a pull request; records go live minutes after a maintainer merges it. A, AAAA, CAA, CNAME, DS, MX, NS, SRV, TLSA, TXT and URL redirects are supported, "proxied": true puts it behind Cloudflare, and nested subdomains are allowed. Root-level names are reserved for developer portfolios and non-commercial software projects, so a personal blog has to use a nested name. The same team also runs .is-a.bot.'
steps_en:
- Sign in to GitHub and fork the is-a-dev/register repository
- Add name.json under domains/ with owner.username and the records you need (usually a CNAME for a website)
- Open a pull request and make any requested changes (do not let AI write it, wrong formats get rejected)
- Once merged, DNS goes live within minutes; bind the domain at your host and enable HTTPS
source_en: 'is-a.dev site and is-a-dev/register README (read 2026-12-03: fork + JSON pull request, live minutes after merge, DNS sponsored by Project Alexandria, separate .is-a.bot); docs.is-a.dev FAQ and Domain Structure (A/AAAA/CAA/CNAME/DS/MX/NS/SRV/TLSA/TXT/URL, "proxied": true, root subdomains for portfolios, NS only in special cases and not for users under 30 days, review 24-72 hours and rarely up to 2 weeks); publicsuffix.org list confirms is-a.dev is on the PSL.'
---
is-a.dev 是 2020 年起的免费二级域名项目，DNS 由 Cloudflare Project Alexandria 赞助，后缀已进 PSL。注册就在 GitHub fork is-a-dev/register，在 domains/ 新建“名字.json”写好 owner 与 records 提 PR，合并后几分钟生效。支持 A、AAAA、CAA、CNAME、DS、MX、NS、SRV、TLSA、TXT 与 URL 跳转，JSON 加“proxied”: true 可走 Cloudflare 智能体，也能开嵌套子域。根级名字只批开发作品集与软件相关非商业项目，同团队另有 .is-a.bot。
