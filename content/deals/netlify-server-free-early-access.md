---
title: '[全球]Netlify Server Early Access期间免费：常驻Node服务、WebSocket、内存状态与长跑AI Agent'
url: netlify-server-free-early-access
category: cloud
link: https://www.netlify.com/blog/introducing-netlify-server/
domain: netlify.com
brand: Netlify
value: 免费（Early Access）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Early Access 期间 Netlify Server 完全免费：可跑常驻 Node 进程、WebSocket / SSE、连接池与缓存，免费套餐 1 实例、闲时自动缩容到 0，适合长跑 Agent 与实时应用
regions: '[全球] Netlify（credit制Free/Personal/Pro与Enterprise），本地需CLI 27.17.0+，无需信用卡'
kyc_level: none
start: '2026-11-10'
end: ''
conditions: 免费只限Early Access期间，GA后改为按「预留内存GB-小时+活跃CPU vCPU-小时」计费；Free与Personal 1实例、其他3实例；空闲即缩容、冷启动需等待；带宽、函数调用、请求数等其他计量项照常计费；API与行为可能随时调整；需Netlify CLI 27.17.0+或netlify init。
steps:
- 在 Netlify 站点上创建或打开一个项目，确认使用 credit 制套餐
- 本地升级到 Netlify CLI 27.17.0 以上，在项目里 netlify init 拉取最新 agent skills
- 写好 server 入口（Node 长驻进程，可直接跑现有 Express / Hono / Fastify / Koa 应用）并随项目部署
- 用 WebSocket 或 SSE 验证长连接与空闲缩容行为，在项目 Server 页面看实例与内存/CPU 用量
risk: 免费有明确期限：GA 后按常驻内存与 CPU 计费，常跑的后端很容易出账单；Free 档只有 1 实例且空闲 5 分钟即缩容，首请求要等冷启动；代码与数据库状态需放 Netlify Database / Blobs，否则实例被替换会丢；Early Access 期间接口与限制可能改动。
source_url: https://www.netlify.com/changelog/2026-11-10-netlify-server-early-access/
source: Netlify 官方发布博客（Introducing Netlify Server）与 2026-11-10 的 Early Access changelog、docs.netlify.com/build/server 定价与限制段（2026-11-20 读取，均写明 Early Access 期间免费）
last_verified: '2026-11-20'
verified: true
draft: false
title_en: '[Global] Netlify Server is free during Early Access: long-lived Node servers, WebSockets, in-memory state and long-running AI agents'
value_en: Free (Early Access)
highlight_en: 'Free during Early Access: long-lived Node servers with WebSockets, in-memory state and long-running agent loops; one instance on the free plan'
regions_en: '[Global] Netlify''s credit-based Free, Personal and Pro plans plus credit-enabled Enterprise; Netlify CLI 27.17.0+ locally, no card'
conditions_en: Free only during early access, with general availability billing reserved memory GB-hours plus active CPU vCPU-hours; Free and Personal get one instance, others three; idle scaling needs a cold start; bandwidth, function calls and requests still bill to the same project; APIs and behaviour may change; Netlify CLI 27.17.0+ or netlify init is needed.
risk_en: 'Free has a hard end: after GA you pay for resident memory and CPU, and an always-on backend can generate a bill quickly; the free plan has one instance and scales to zero after five idle minutes, so first requests wait on a cold start; state must live in Netlify Database or Blobs or it is lost when an instance is replaced; APIs and limits can change during Early Access.'
body_en: 'Netlify launched Netlify Server in early access on 10 November 2026, running a backend as a long-lived Node.js process with native WebSockets and Server-Sent Events, in-memory pools and caches and one instance serving many requests concurrently, scaling to zero five minutes after going idle and waking on the next request. Netlify says it is free during early access: the credit-based Free and Personal plans get one instance and paid plans and credit-enabled Enterprise up to three. Existing Express, Hono, Fastify and Koa apps deploy unchanged, and an agent loop can run long in one process, keep state in memory and push progress to a page over WebSockets.'
steps_en:
- Create or open a project on Netlify and confirm it is on a credit-based plan
- Upgrade to Netlify CLI 27.17.0 or later and run netlify init in the project to pull the latest agent skills
- Write the server entry as a long-lived Node process (an existing Express, Hono, Fastify or Koa app works as-is) and deploy it with the project
- Verify long connections and idle scale-down over WebSocket or SSE, and watch instance, memory and CPU usage on the project's Server page
source_en: Netlify's official Introducing Netlify Server post, the 2026-11-10 Early Access changelog and the docs.netlify.com/build/server pricing and limits sections (read 2026-11-20; all state it is free during Early Access)
---
Netlify 2026-11-10上线Netlify Server（Early Access）：把后端跑成长驻Node.js进程，天然支持WebSocket与Server-Sent Events、内存连接池与缓存、单实例并发处理大量请求，空闲5分钟后自动缩容到0再由请求唤醒。官方明确「Early Access期间免费」，credit制Free与Personal可开1个实例，其他付费与Enterprise（开启credit）可到3个。既有Express/Hono/Fastify/Koa应用可原样部署；Agent循环可在一个进程里跑很久、状态留在内存、用WebSocket把进度推给页面。
