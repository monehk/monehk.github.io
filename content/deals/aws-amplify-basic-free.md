---
title: '[全球]AWS Amplify Basic永久免费档：25个应用＋2个后端，用满暂停不扣费'
url: aws-amplify-basic-free
category: cloud
link: https://aws.amazon.com/amplify/pricing/
domain: aws.amazon.com
brand: AWS Amplify
value: 每月 $0：25 个应用、2 个后端、100GB 流量
value_num: 0
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 托管、PostgreSQL 数据库、登录与 Data API 全在 Basic 里；额度用尽资源暂停到下月，官方写明 Basic 永不产生费用
regions: '[全球] 线上，需 AWS 账号（注册通常要信用卡验证）'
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
conditions: 多数新客户注册 AWS 免卡，可能被要求 $1 预授权验证（Basic 本身不产生费用）；单账号 25 应用、2 后端、10 分支；额度用满即暂停，不自动升级。
steps:
- 登录 AWS 控制台，打开 Amplify 并选 Basic 计划
- 连接 Git 仓库或上传构建，创建第一个应用与前端环境
- 需要数据库和登录时再建后端（PostgreSQL + Auth + Data API）
- 在 Amplify 用量面板看剩余额度，用满后等次月重置
risk: 注册 AWS 账号一般要绑信用卡，别误开其他计费服务；额度用满只是暂停，整个站点会停到下月；后端数据库只有 1GB，超了要升 Pro（$20/月）；Pro 以上超量可按开并设上限。
source: AWS 官方 Amplify 定价页 2026-12-02 实读：Basic $0/mo，25 个应用各 2 环境、2 个后端与 10 分支、托管 5 vCPU-hrs 与 400 GB-hrs、每后端 100 BCU-hrs 与 1GB 数据库、100GB 数据传输与 1M 请求、WAF 与 Shield Standard；原文写明额度用完该资源暂停到下月、Basic never costs you anything；Pro $20/月、Pro Plus $45/月
last_verified: '2026-12-02'
verified: true
draft: false
title_en: '[Global] AWS Amplify Basic: a permanent free plan with 25 apps and 2 backends that pauses instead of billing'
value_en: '$0 a month: 25 apps, 2 backends, 100 GB transfer'
highlight_en: Hosting, a PostgreSQL database, auth and a data API are all in Basic; when an allowance runs out the resource pauses until next month, and AWS states Basic never costs anything
regions_en: '[Global] Online; an AWS account is required and sign-up usually verifies a card'
conditions_en: Most new customers sign up for AWS without a card and a $1 authorisation may be requested; an AWS account is needed and Basic itself costs nothing; 25 apps, 2 backends and 10 branches per account; hitting a limit pauses the resource rather than upgrading.
risk_en: Signing up for AWS usually requires a card, and other billable services are easy to switch on by mistake; hitting an allowance pauses the whole site until next month; the backend database is capped at 1 GB and Pro costs $20 a month beyond it; on Pro and above overages can be enabled with a cap.
body_en: 'AWS Amplify bundles front-end hosting with a backend (PostgreSQL database, auth and data API) into one plan. Basic costs $0 a month: up to 25 apps with 2 environments each, 2 backends and 10 branches in total; hosting gets 5 vCPU-hours and 400 GB-hours of memory a month, each backend 100 BCU-hours and 1 GB of database storage; 100 GB of data transfer and 1M requests are included, plus WAF and Shield Standard. When an allowance runs out the resource pauses until the next reset instead of moving to a paid plan or billing overages.'
steps_en:
- Sign in to the AWS console, open Amplify and choose the Basic plan
- Connect a Git repository or upload a build to create the first app and environment
- Add a backend (PostgreSQL, Auth, Data API) if the app needs a database and logins
- Watch remaining allowances in the Amplify usage panel and wait for the monthly reset
source_en: 'AWS official Amplify pricing page read on 2 December 2026: Basic at $0 per month with 25 apps and 2 environments each, 2 backends and 10 branches, 8 vCPU-hours hosting and 400 GB-hours memory, 100 BCU-hours and 1 GB database per backend, 100 GB transfer and 1M requests, WAF and Shield Standard; the page states that when an allowance is used the resource pauses until next month and that Basic never costs anything; Pro $20 and Pro Plus $45 per month'
---
AWS Amplify 把前端托管、后端（PostgreSQL 数据库 + 登录 + Data API）合成一个套餐。Basic 档 $0/月：最多 25 个应用（各 2 个环境）、合计 2 个后端与 10 个分支；托管每月 5 vCPU 小时 + 400 GB 小时内存，后端每个 100 BCU 小时、1GB 数据库存储；另含 100GB 数据传输与 100 万次请求，以及 WAF 与 Shield Standard。额度用完对应的资源会暂停到下次重置，不会自动跳到付费档，也不会补扣费用。
