---
title: '[全球]NewsNow：22.6K Star实时热点聚合，免费开源可零成本自部署（MIT）'
url: newsnow-realtime-news-aggregator
category: software
link: https://github.com/newsnext/newsnow
domain: github.com
brand: NewsNow
value: 免费（MIT 开源）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 干净实时热点阅读器：聚合多个资讯源、默认 30 分钟缓存、GitHub 登录同步订阅源，支持 MCP server；fork 后导进 Cloudflare Pages／Vercel 即可零成本自部署
regions: '[全球] 官方站在线用；自部署可选 Cloudflare Pages／Vercel'
kyc_level: none
identity_requirement: none
residency_requirement: none
phone_requirement: none
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 官方站直接看；自部署需 GitHub 账号与 Cloudflare Pages／Vercel，登录同步要自建 GitHub App；免费部署有平台额度与缓存限制；抓取源可能随时失效，需自行维护。
steps:
- 先打开 newsnow.busiyi.world 试用
- 要自部署就 fork newsnext/newsnow，导入 Cloudflare Pages 或 Vercel
- 构建命令填 pnpm run build，输出目录 dist/output/public
- 需要 GitHub 登录同步就建 GitHub App，把回调设为 https://你的域名/api/oauth/github
risk: 官方站与自部署都依赖第三方资讯源，源挂了对应板块就空；免费部署受平台额度与冷启动影响；GitHub App 的 Secret 要自己保管；作者已预告下一代 NewsNext，接口与结构可能大改。
source: GitHub newsnext/newsnow
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] NewsNow: 22.6k-star real-time news aggregator, free open source and self-hostable (MIT)'
value_en: Free (MIT)
highlight_en: A clean real-time trending news reader with multiple sources, a 30-minute default cache, GitHub login to sync feeds and an MCP server; fork it into Cloudflare Pages or Vercel to self-host for free.
regions_en: '[Global] Use the official site, or self-host on Cloudflare Pages or Vercel'
conditions_en: The official site needs nothing; self-hosting needs a GitHub account and Cloudflare Pages or Vercel, and login sync needs your own GitHub App; free hosting has platform quotas and cache limits; scraped sources can break and need upkeep.
risk_en: Both the official site and self-hosting depend on third-party news sources, so a dead source empties its section. Free hosting is subject to quotas and cold starts. Keep the GitHub App secret safe. The author has announced a next-generation NewsNext, so APIs and structure may change.
body_en: 22,640 stars under the MIT license, moved from ourongxing/newsnow to newsnext/newsnow. It offers a real-time trending feed, a clean reading UI, GitHub OAuth login that syncs your sources, a 30-minute default cache that logged-in users can force-refresh, adaptive scraping (minimum 2 minutes) based on each source to reduce IP bans, and an MCP server (npx newsnow-mcp-server). To self-host, fork the repo and import it into Cloudflare Pages or Vercel with build command pnpm run build and output directory dist/output/public; for login sync, create a GitHub App and fill in the Client ID and secret.
steps_en:
- Try it first at newsnow.busiyi.world
- To self-host, fork newsnext/newsnow and import it into Cloudflare Pages or Vercel
- Set the build command to pnpm run build and the output directory to dist/output/public
- For GitHub login sync, create a GitHub App with the callback https://your-domain/api/oauth/github
source_en: GitHub newsnext/newsnow
---
22,640 Stars、MIT 协议，仓库已从 ourongxing/newsnow 迁到 newsnext/newsnow。功能：实时热点流、干净阅读界面、GitHub OAuth 登录并同步订阅源、默认 30 分钟缓存（登录用户可强制刷新）、按源更新频率自适应抓取（最短 2 分钟）以降低被封风险，并提供 MCP server（npx newsnow-mcp-server）。自部署方式是 fork 仓库后导入 Cloudflare Pages 或 Vercel，构建命令 pnpm run build、输出目录 dist/output/public；要登录同步就再建一个 GitHub App 填 Client ID／Secret。
