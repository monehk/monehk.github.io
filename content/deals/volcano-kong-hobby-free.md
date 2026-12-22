---
title: '[全球]Volcano（Kong）Hobby免费云：函数+Postgres+Auth+实时，免绑卡、超额只暂停不计费'
url: volcano-kong-hobby-free
category: cloud
link: https://volcano.dev/pricing
domain: volcano.dev
brand: Volcano
value: $0 免费档（1GB Postgres、512MB 存储、10万次调用/月）
value_num: 5
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Kong 的 agent 云：函数、Next.js 前端、durable functions、代码沙箱、分支式 Postgres、Auth、对象存储与实时消息全在一个项目里；Hobby $0 免绑卡，额度用尽只暂停、不扣费
regions: '[全球] volcano.dev 官网或 CLI 注册；免费档免绑卡，无地区限制'
kyc_level: none
identity_requirement: email
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 免绑卡注册；免费档是硬上限（额度到顶资源暂停到下月）、函数 30 秒超时、128MB 内存、日志留 1 天、项目级 60 req/s，只够开发与小流量；Superagent $17/月起才适合生产。
steps:
- 安装 CLI：npm i -g @volcano.dev/cli，再 volcano connect --signup（免绑卡）
- 在你的编码 agent 里让它按 CLI 提示建项目、写函数与前端
- 部署后打开 volcano.dev 面板看额度与日志，确认 Hobby 档没有绑定付款方式
- 需要上线公开流量再升 Superagent（$20/月，年付 $17/月）
risk: 早期产品，2026-11-20 才公开发布，第三方独立测试几乎没有；免费档硬上限且资源会暂停，别拿它跑生产或公开站点；免费额度与条款官方可随时调整；自愈 LavaFlow 会往你的仓库提交修复 PR，先给小范围仓库试。
source_url: https://volcano.dev/pricing
source: Volcano 官方定价页（2026-11-25 实读：HOBBY $0、no credit card needed、10 万次函数与前端调用、10 万实时事件、512MB 存储、1GB 数据库、5GB·小时沙箱、5,000 durable 执行、超额暂停不计费）+ Product Hunt 2026-11-20 发布 + LavaFlow 官方介绍页
last_verified: '2026-11-25'
verified: true
draft: false
title_en: '[Global] Volcano (Kong) Hobby free tier: functions, Postgres, auth and realtime with no card, overages pause instead of billing'
value_en: $0 free tier (1GB Postgres, 512MB storage, 100K invocations a month)
highlight_en: Kong's agent cloud puts functions, Next.js frontend hosting, durable functions, code sandboxes, branchable Postgres, auth, object storage and realtime messaging in one project; Hobby is $0 with no card and pauses at its allowance instead of charging you
regions_en: '[Global] Sign up on volcano.dev or from the CLI; no card on the free tier and no regional restriction'
conditions_en: No card to sign up; Hobby is hard-capped (resources pause until next month at the allowance), with 30-second function timeouts, 128MB memory, one-day logs and 60 requests per second per project, so it suits development and light traffic; production needs Superagent from $17 a month.
risk_en: An early product that only went public on 20 November 2026, with almost no independent testing; Hobby is hard-capped and resources pause, so do not run production or public sites on it; free allowances and terms can change at any time; the self-healing LavaFlow opens fix pull requests against your repository, so start with a small repo.
body_en: 'Turn Claude Code, Codex, Cursor, OpenCode or Pi into your deployer: run `npm i -g @volcano.dev/cli && volcano connect --signup` and the agent creates the project, writes the functions, stands up the Next.js frontend and deploys it. One project holds functions (JS/TS/Python/Ruby), durable functions that can suspend for up to a year, human approvals, isolated sandboxes, Postgres with pgvector and branching, Google/GitHub/Microsoft/Apple sign-in, private object storage and realtime messaging; LavaFlow watches the live app and the codebase and opens fix pull requests. Hobby is $0: 100,000 function and frontend invocations, 100,000 realtime events, 512MB storage, a 1GB database, 5GB-hours of sandbox, 5,000 durable executions and 10GB of transfer a month, with unlimited users and MAU.'
steps_en:
- Install the CLI with npm i -g @volcano.dev/cli, then run volcano connect --signup (no card)
- Have your coding agent create the project, functions and frontend from the CLI prompts
- Open the volcano.dev dashboard to check usage, logs and that Hobby has no payment method attached
- Upgrade to Superagent ($20 a month, $17 billed annually) once you need public traffic
source_en: 'Volcano official pricing page (read on 25 November 2026: HOBBY $0, no credit card needed, 100K function and frontend invocations, 100K realtime events, 512MB storage, 1GB database, 5GB-hours of sandbox, 5,000 durable executions, pauses rather than billing) plus the Product Hunt launch on 20 November 2026 and the official LavaFlow page'
---
把 Claude Code、Codex、Cursor、OpenCode、Pi 装成部署员：`npm i -g @volcano.dev/cli && volcano connect --signup`，agent 自己建项目、写函数、起 Next.js 前端并部署。一个项目内含函数（JS/TS/Python/Ruby）、durable functions（最多挂起一年）、人工审批、隔离沙箱、带 pgvector 与分支的 Postgres、Google/GitHub/Microsoft/Apple 登录、私有对象存储与实时消息；另带 LavaFlow，监控线上代码并直接提修复 PR。Hobby $0：每月 10 万次函数与前端调用、10 万条实时事件、512MB 存储、1GB 数据库、5GB·小时沙箱、5,000 次 durable 执行、10GB 流量，用户与 MAU 不限。
