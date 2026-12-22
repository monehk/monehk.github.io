---
title: '[全球]JS.ORG免费二级域名：开源JS项目专用.js.org，GitHub PR审核'
url: js-org-free-subdomain
category: cloud
link: https://js.org/
domain: js.org
brand: JS.ORG
value: 免费二级域名（$0/年）
value_num: 10
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 2015 年至今的 JS 社区后缀、已进 PSL：内容必须与 JavaScript 生态直接相关（npm 包、JS 工具、文档站），仓库加 CNAME 再提 PR，通常 24 小时内生效，DNS 由 Cloudflare 免费支撑
regions: '[全球] GitHub账号；内容须属JavaScript生态'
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
conditions: 需 GitHub 账号与已上线的站点；内容必须直接服务 JavaScript 生态，个人博客/作品集不批；不能放占位页或自动跳转；需在仓库加 CNAME 并提 PR。
steps:
- 把站点发布到 GitHub Pages（或其他支持 CNAME 自定义域名的托管）
- 在仓库加一行 CNAME 写成 名字.js.org，或在 Pages 设置里填该域名
- fork js-org/js.org，把你的子域加进列表文件并提 PR
- 合并后 24 小时内生效，回托管平台开 HTTPS 即可
risk: 审核看内容关联度，普通站会被直接拒；免费后缀以 CNAME 指向网页为主，不适合拿来收发邮件；站点内容跑偏或长期空置会被下线；名字与 GitHub 用户名/仓库绑定，改名后可能要重新提 PR。
source: js.org 官网与 js-org/js.org README（2026-12-03 实读：2015 年创立、四步流程、24 小时内生效、DNS 由 Cloudflare 支撑、内容须与 JavaScript 生态直接相关且个人主页/作品集/占位页/自动跳转不批）；publicsuffix.org 官方名单核对 js.org 已列入 PSL。
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] JS.ORG free subdomain: .js.org for open-source JavaScript projects'
value_en: Free subdomain ($0/yr)
highlight_en: 'A JavaScript community suffix since 2015 and already on the PSL: the site must be directly related to the JavaScript ecosystem (npm packages, JS tools, documentation sites), add a CNAME, open a pull request and it is live within 24 hours, with DNS run on Cloudflare.'
regions_en: '[Global] GitHub account; site must be directly about JavaScript'
conditions_en: A GitHub account and a live site; content must directly serve the JavaScript ecosystem, so personal blogs and portfolios are rejected; no placeholder pages or automatic redirects; a CNAME in the repo plus a pull request.
risk_en: Reviewers check how closely the content relates to JavaScript, so an ordinary site is rejected; the subdomain is mainly a CNAME for a website and is not meant for email; a site that drifts off topic or stays empty can be removed; the name is tied to your GitHub username or repo, so a rename may need a new pull request.
body_en: 'JS.ORG has run since 2015 and gives .js.org subdomains to JavaScript ecosystem sites, with DNS on Cloudflare''s free plan; the suffix is on the PSL. Put the site on GitHub Pages or another host that supports custom domains, add a one-line CNAME file (or set the custom domain in Pages settings), then open a pull request against js-org/js.org to add the subdomain to its list; it usually goes live within 24 hours. The name can be your GitHub username or the repository name. The content rule is strict: the site must be directly related to JavaScript, such as an npm package, a JS tool or a library''s documentation; a site that merely uses JavaScript, a personal homepage or portfolio, a placeholder or an automatic redirect is rejected.'
steps_en:
- Publish the site on GitHub Pages or another host that supports a custom domain via CNAME
- Add a CNAME file containing name.js.org, or set the custom domain in Pages settings
- Fork js-org/js.org, add your subdomain to the list and open a pull request
- After the merge takes effect within 24 hours, enable HTTPS at your host
source_en: 'js.org website and js-org/js.org README (read 2026-12-03: running since 2015, four steps, live within 24 hours, DNS on Cloudflare, content must be directly related to the JavaScript ecosystem while personal pages, portfolios, placeholders and automatic redirects are rejected); publicsuffix.org list confirms js.org is on the PSL.'
---
JS.ORG 从 2015 年运营至今，专给 JavaScript 生态的站点发 .js.org 二级域名，DNS 跑在 Cloudflare 上，后缀已进 PSL。用法：先把站点放到 GitHub Pages 或其他支持自定义域名的托管，在仓库加一行 CNAME（或在 Pages 设置里填域名），再向 js-org/js.org 仓库提 PR，通常 24 小时内生效；名字可取 GitHub 用户名或仓库名。规则很硬：内容必须与 JS 生态直接相关（npm 包、JS 工具、库文档），只是“用了 JavaScript”的站、个人主页、占位页与自动跳转一律不批。
