---
title: '[全球]ExtraOrbital免费云资源：MongoDB 512MB、Redis 256MB、S3 1GB、AI额度$5，免注册免绑卡'
url: extraorbital-free-tier-agents
category: cloud
link: https://extraorbital.dev/pricing
domain: extraorbital.dev
brand: ExtraOrbital
value: ≈$13（$5 AI额度+数据库/存储/向量免费额度）
value_num: 13
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 一条 npx 命令给项目配齐数据库与对象存储：MongoDB 512MB、Redis 256MB/50万命令每月、S3 1GB、Postgres 1个、向量库1GB，凭证直接写进 .env；免注册、免绑卡、无签名表单
regions: '[全球] 纯API/CLI开通，无需地区证明；单可用区，无SLA'
kyc_level: none
identity_requirement: none
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: Free计划免信用卡、免注册表单；额度全账号共享，只属于Free计划（付费计划从第一单位起计费）；资源30天不用先预警再删除；桶内文件上传30天后删除；无备份、无SLA、单可用区；服务处于developer preview，额度与价格随时可能调整。
steps:
- 在项目目录跑 npx extraorbital add mongo（或 redis/s3/vector/ai）
- 按提示读 .env 里自动写入的连接串与密钥
- 代码里直连使用；30天内至少用一次避免资源被回收
- 需要备份或长期保存再升级到 $20/人/月 的按量计划
risk: developer preview，条款与价格可随时改；无备份，删了不恢复；文件30天内必删，不能当网盘；免费额度是「账号一套」而非每个资源一份；单可用区无SLA，不要放生产数据。
source_url: https://extraorbital.dev/pricing
source: ExtraOrbital官方Pricing与Resources页（2026-11-28实读：MongoDB 512MB、Redis 256MB/500K、S3 1GB/10K、向量1GB/10K每日、Postgres 1库、Free计划无卡无注册、$5.00一次性模型额度、30天闲置删除）+ AGENTS.md 同级说明
last_verified: '2026-11-28'
verified: true
draft: false
title_en: '[Global] ExtraOrbital free cloud: MongoDB 512MB, Redis 256MB, S3 1GB and $5 of AI, no signup or card'
value_en: About $13 (a $5 AI allowance plus database, storage and vector free allowances)
highlight_en: 'One npx command wires a project to a free stack: MongoDB 512MB, Redis 256MB and 500K commands a month, S3 1GB, one Postgres database and a 1GB vector index, with credentials written straight into .env; no signup form, no card'
regions_en: '[Global] Provisioned by API/CLI with no regional proof needed; single zone, no SLA'
conditions_en: The Free plan needs no card and no signup form; allowances are shared across the account and belong to the Free plan only, since paid plans bill from the first unit; a resource untouched for 30 days is deleted after a warning; uploaded files are deleted after 30 days; no backups, no SLA, single zone; the service is in developer preview and terms can change.
risk_en: It is a developer preview, so limits and prices can change without notice; there are no backups; uploaded files are deleted within 30 days so it is not storage; the allowance is one per account, not per resource; single zone with no SLA, so keep production data out.
body_en: 'ExtraOrbital gives each account one shared set of free allowances rather than one per resource: MongoDB 512MB, Redis 256MB with 500K commands a month, S3 1GB with 10K simple requests, one Postgres database billed from the $5 account allowance, a 1GB vector index with 10K queries and 10K updates a day, and 30 Git repositories in preview. AI goes through an OpenRouter gateway with $5 once, limited to cheap models, and Whisper transcription models are included. Running npx extraorbital add mongo writes MONGODB_URI, REDIS_URL and OPENROUTER_API_KEY into .env, which makes it a quick way to give a coding agent a working environment.'
steps_en:
- Run npx extraorbital add mongo (or redis, s3, vector, ai) in your project
- Read the connection strings and keys it writes into .env
- Connect your code; touch the resource at least once every 30 days
- Upgrade to the $20 per member per month plan if you need backups or persistence
source_en: 'ExtraOrbital official pricing and resources pages (read 2026-11-28: MongoDB 512MB, Redis 256MB/500K, S3 1GB/10K, vector 1GB, one Postgres database, Free plan without card or signup, $5 one-time model allowance, 30-day idle deletion) plus its AGENTS.md'
brand_en: ExtraOrbital
---
ExtraOrbital给每个账号一套预算内的免费额度（全账号共享、不按资源各发一份）：MongoDB 512MB、Redis 256MB+50万命令/月、S3 1GB+1万次简单请求、Postgres 1个库（存储从$5账户额度扣）、向量索引1GB（每天1万查询+1万更新）、Git 30个仓库（实验）。AI走OpenRouter网关，前$5额度只能用便宜模型，一次性；转写可用whisper-1/gpt-4o-mini-transcribe。npx extraorbital add mongo 之类命令会把MONGODB_URI、REDIS_URL、OPENROUTER_API_KEY写进 .env，适合给coding agent临时搭环境。
