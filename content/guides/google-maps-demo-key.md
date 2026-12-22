---
title: "Google Maps Demo Key 免绑卡教程：每天每 API 免费 100 次，零扣费做原型"
url: google-maps-demo-key
description: "Google Maps Demo Key 用个人 Gmail 可领，不绑卡：Maps JS、Places、路线与天气等每个 API 每天免费 100 次，超量暂停不扣费。"
category: ai
date: 2026-12-11T17:00
verified: 2026-12-11
draft: false
lang: both
deal: google-maps-demo-key
related_guides:
  - free-ai-api-credits
read_note: "Google Maps Demo Key 官方页（2026-12-08 更新）、Maps Demo 项目条款、禁售地区页与 Google AI Studio 文档，2026-12-11 逐页实读；两份官方文档对 API 覆盖范围说法不一致的地方写进「提醒与待核实」。"
title_en: "Google Maps Demo Key: free 100 calls/day, no card"
description_en: "A personal Gmail gets a Google Maps Demo Key with no card or billing: Maps JS, Places, Routes and Weather at 100 free calls a day each, paused not charged."
answer_en: "A personal Gmail gets a Google Maps Demo Key with no card and no Cloud billing account: 100 requests a day to each supported API, counted per API and reset the next day, and running out only pauses calls instead of billing you. It covers Maps JS, Places (New), Geocoding v4, Compute Routes and Weather, and is for testing and prototyping only, never production. Checked 11 December 2026."
read_note_en: "Google's Maps Demo Key page (updated 8 December 2026), the Maps Demo Project terms, the prohibited-territories page and the Google AI Studio docs, all read on 11 December 2026; where two official pages disagree on API coverage, the guide says so under Caveats."
body_en: |
  The Maps Demo Key is Google's free way into Google Maps Platform for prototyping: no card, no Cloud billing account, just a personal Gmail. This guide goes in the order that matters — eligibility and claiming, which APIs you can call, how the quota works, how AI Studio injects a key for you, and what to change before going live.

  ## The short answer: no card, 100 calls a day per API, prototyping only

  - **What it costs**: Nothing. No card and no Cloud billing account, and running out of quota only pauses calls instead of billing you. See Step 3.
  - **What you get**: 100 requests a day to each supported API, counted per API and reset the next day. See Step 3.
  - **What it is for**: Testing and prototyping only, never production, covering Maps JS, Places (New), Geocoding v4, Compute Routes, Weather and more. See Steps 2 and 5.

  ## Step 1: check eligibility and claim the key

  - **Account**: A personal Google Account such as an @gmail.com address; Google Workspace corporate accounts are not eligible.
  - **Location**: Google judges eligibility from your current IP address and your account location together, so prohibited territories are refused and a different network can be too.
  - **Claiming**: Sign in, open developers.google.com/maps/demo-key, select Get a Demo Key and accept the Maps Demo Project terms; the key appears at once and a follow-up email explains how to retrieve it.
  - **One per account**: Each Google account may hold only one Maps Demo Project at a time, so clear an old one before starting another.

  ## Step 2: which APIs you can call

  - **Maps JavaScript API**: 2D and 3D maps with satellite and terrain views, markers and info windows, click handling, custom and JSON styles, the Places UI Kit, drawing tools and the Place class.
  - **Places API (New)**: Place search and details.
  - **Geocoding API v4**: Turn addresses or place IDs into coordinates.
  - **Compute Routes**: A route between two locations.
  - **Weather API**: Weather data for a place.
  - **Maps Experience agent tools**: Geospatial grounding for AI applications, formerly Maps Grounding Lite.
  - **Not included**: User-generated photos and reviews, plus Route Optimization, Solar and Nav Connect, which need a standard key.

  ## Step 3: how the quota works and why nothing is charged

  - **Per API, not pooled**: Each supported API gets its own 100 requests a day rather than one shared allowance.
  - **Paused, not billed**: When a day's limit is reached, usage stops until the following day instead of rolling into paid usage.
  - **Limits can change**: Google says the usage limits may be enforced, adjusted or zeroed at any time without notice.
  - **No SLA**: The Demo Project comes with no uptime guarantee, no support and no promise it will keep running.

  ## Step 4: let AI Studio inject the key

  - **Automatic provisioning**: Describe a geospatial app in AI Studio Build and a Set up Google Maps Platform card appears; click Enable Google Maps.
  - **Where it lands**: The key is stored in the project's secrets as GOOGLE_MAPS_PLATFORM_KEY, which your generated code reads as an environment variable.
  - **Enable it by hand too**: Settings, then Integrations, then Google Maps Platform, or paste an existing key under Settings and Secrets.
  - **Same quota**: A key issued through AI Studio is still a Demo Key with 100 calls a day per API.

  ## Step 5: what to change before production

  - **Move to a billed key**: Add a Cloud billing account to the project or create a standard key with billing enabled; the old demo key keeps working while you switch.
  - **Restrict the key**: A production key should carry API restrictions and application restrictions such as HTTP referrers, an IP range or an app signature.
  - **Never ship a key in client code without a referrer lock**: Keys used in browsers are visible, so the referrer and API restrictions are the actual protection.
  - **Budget from the pricing page**: Once billed, usage follows Google Maps Platform pricing, so check the current pricing page for free thresholds before you rely on them.

  ## FAQ

  - **Do I need a credit card?**: No. Neither claiming the Demo Key nor calling the supported APIs needs a billing account; billing only comes in when you upgrade to production.
  - **Is 100 a day the total or per API?**: Per API. Maps JavaScript, Geocoding and Weather each get their own 100 a day, counted separately.
  - **Can I be charged for going over?**: No. Reaching the limit pauses usage until the next day, which Google describes as no risk of charges.
  - **Why am I not eligible?**: The usual three reasons are a Workspace account, a prohibited territory judged by IP and account location, or an existing Demo Project on the account.
  - **Can I run a production site on it?**: No. The terms prohibit production use, so swap in a billed key with restrictions first.

  ## Caveats and open questions

  - **Not a promise of "free forever"**: Google does not say the Demo Key is permanent, and the terms allow it to adjust or zero the limits and suspend the project at any time; treat it as available now, not guaranteed.
  - **Two official pages disagree on coverage**: The Demo Key page lists a limited set of APIs, while the AI Studio docs table says new users get all APIs except Route Optimization, Solar and Nav Connect. Trust the Demo Key page and what your own testing shows.
  - **Prohibited territories**: Google keeps a separate Maps Platform prohibited-territories list; check it before you start.
  - **When the day resets**: The Demo Key page only says usage pauses until the following day and the AI Studio docs say every 24 hours; the time zone used is not stated.

  ## Related on this site

  - [2026 free AI API credits: nine providers without a card](/en/guides/free-ai-api-credits/)
  - [AWS, Azure, Google Cloud and Oracle free tiers compared (2026)](/en/guides/cloud-free-tier-comparison/)

  ## Sources

  - [Get a Maps Demo Key and use it with Google Maps Platform](https://developers.google.com/maps/demo-key): eligibility, supported APIs, the 100-a-day quota and the claim steps.
  - [Maps Demo Project Terms of Service](https://cloud.google.com/terms/maps-platform/demo-project-terms): one project per account, adjustable limits, no production use and no SLA.
  - [Google Maps Platform in AI Studio](https://developers.google.com/maps/ai/ai-studio): automatic provisioning, GOOGLE_MAPS_PLATFORM_KEY and the 100-a-day quota.
  - [Maps Platform prohibited territories](https://cloud.google.com/maps-platform/terms/maps-prohibited-territories): the markets where Google Maps Platform cannot be used.
---
Google 的 Maps Demo Key 是给 Google Maps Platform 做原型用的免费钥匙：不用绑卡、不用开 Cloud 结算账号，个人 Gmail 就能领。这篇按领取、能调哪些 API、配额怎么算、AI Studio 怎么自动注入、上线前要换什么 key 的顺序写。

## 先说结论：不绑卡、每天每 API 100 次，只够做原型

- **要花多少钱**：0。不用填卡、不用开结算，额度用完只是暂停调用，不会产生账单。见「第三步」。
- **给多少**：每个支持的 API 每天 100 次，按 API 分开计算，次日恢复。见「第三步」。
- **能拿来干什么**：只许测试和原型，不能上生产；覆盖 Maps JS、Places (New)、Geocoding v4、Compute Routes、Weather 等。见「第二步」和「第五步」。

## 第一步：确认资格并领到 key

- **账号**：必须是个人 Google 账号（@gmail.com 这类），Google Workspace 企业账号不行。
- **地区**：官方按「当前 IP + 账号所在地区」一起判断，禁售地区领不到，换个网络环境也可能被拒。
- **领取**：登录后打开 developers.google.com/maps/demo-key，点 Get a Demo Key，接受 Maps Demo 项目条款，key 当场显示，同时会收到一封说明邮件。
- **一账号一个**：同一个 Google 账号同一时间只能有一个 Demo 项目，旧的要先处理掉。

## 第二步：能用哪些 API

- **Maps JavaScript API**：2D/3D 地图、卫星与地形、标记与信息窗、点击事件、自定义与 JSON 样式、Places UI Kit、绘制工具、Place 类。
- **Places API (New)**：地点搜索与详情。
- **Geocoding API v4**：把地址或 Place ID 转成坐标。
- **Compute Routes**：两点之间的路线。
- **Weather API**：按地点查天气。
- **Maps Experience agent tools**：给 AI 应用接地理数据，原名 Maps Grounding Lite。
- **不在范围内**：用户上传的照片和评论；Route Optimization、Solar、Nav Connect 三个 API 要正式 key 才有。

## 第三步：配额怎么算，为什么不会扣费

- **按 API 各算**：每个支持的 API 各有 100 次/天，不是一个共用总额度。
- **超了就停**：当天额度用完后暂停到次日，不会自动转成付费调用。
- **额度会变**：官方写明使用限制可随时执行、调整甚至清零，不另行通知。
- **没有 SLA**：Demo 项目不承诺可用性、不提供支持，也不保证一直运行。

## 第四步：让 AI Studio 自动注入 key

- **自动发 key**：在 AI Studio Build 里描述一个带地图的需求，会出现「Set up Google Maps Platform」卡片，点 Enable Google Maps 即可。
- **注入位置**：key 会存进项目的 secrets，变量名是 GOOGLE_MAPS_PLATFORM_KEY，生成的代码按环境变量读取。
- **也能手动开**：Settings → Integrations → Google Maps Platform，或在 Settings → Secrets 里填一个已有的 key。
- **配额一样**：AI Studio 发的也是 Demo Key，每个 API 每天 100 次。

## 第五步：原型之后怎么上生产

- **换成正式 key**：给项目加 Cloud 结算账号，或新建一个开了结算的标准 key；切换期间旧 Demo key 还能用。
- **给 key 加限制**：正式 key 至少设 API 限制和应用限制（HTTP Referer、IP 段或 App 签名）。
- **前端 key 必须有 Referer 锁**：浏览器里用的 key 一定会暴露，Referer 与 API 限制才是实际保护。
- **成本按定价页算**：换成正式 key 后按 Google Maps Platform 定价计费，免费额度以定价页当期说明为准。

## 常见问题

- **要绑信用卡吗？**：不用。领 Demo Key 和调用支持的 API 都不需要结算账号，只有升级到生产才要加结算。
- **100 次是总共还是每个 API？**：每个 API 各 100 次/天。Maps JS、Geocoding、Weather 分别计算。
- **超额会扣钱吗？**：不会。到上限暂停到次日，官方写明没有扣费风险。
- **为什么我领不到？**：常见三种原因：用的是 Workspace 企业账号、按 IP 和账号地区判定属于禁售地区、账号已经有一个 Demo 项目。
- **能拿它跑生产站吗？**：不能。条款禁止生产使用，上线前要换带结算的 key 并加限制。

## 提醒与待核实

- **不是「永久免费」承诺**：官方没说 Demo Key 会永久存在，条款保留随时调整或清零额度、停用 Demo 项目的权利；按「现在有、随时可能变」看待。
- **两份官方文档不一致**：Demo Key 主页列的是有限支持清单；AI Studio 文档的表格写新用户「除 Route Optimization / Solar / Nav Connect 外全部 API」。以 Demo Key 主页清单和实测为准。
- **禁售地区**：Google 另有一份 Maps Platform 禁售地区清单，开通前对照该清单。
- **每日重置时点**：官方只说「暂停到次日」，AI Studio 文档写每 24 小时重置，具体按哪个时区没写明。

## 站内相关

- [2026 免费 AI API 额度：9 家免卡与实名门槛](/guides/free-ai-api-credits/)
- [AWS/Azure/GCP/Oracle 免费额度对比（2026）](/guides/cloud-free-tier-comparison/)

## 来源与参考

- [Get a Maps Demo Key and use it with Google Maps Platform](https://developers.google.com/maps/demo-key)：资格、支持的 API、每天 100 次配额与领取步骤。
- [Maps Demo Project Terms of Service](https://cloud.google.com/terms/maps-platform/demo-project-terms)：一账号一 Demo 项目、可调额度、禁生产、无 SLA。
- [Google Maps Platform in AI Studio](https://developers.google.com/maps/ai/ai-studio)：自动发 key、GOOGLE_MAPS_PLATFORM_KEY 与每天 100 次配额。
- [Maps Platform 禁售地区](https://cloud.google.com/maps-platform/terms/maps-prohibited-territories)：不能用 Google Maps Platform 的市场清单。
