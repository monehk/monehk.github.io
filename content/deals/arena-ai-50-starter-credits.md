---
title: '[全球]Arena AI新注册送$50额度：Claude 5.5、GPT-6按官方价直连，免绑卡'
url: arena-ai-50-starter-credits
category: ai
link: https://arena.ai/
domain: arena.ai
brand: Arena AI
value: $50 新手额度
value_num: 50
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: 注册后在设置页出现 $50.00 starter funds，不用绑卡；默认 Arena Router 可直接接进 Claude Code、Codex、OpenCode，按厂商官方价不加价
regions: '[全球] 邮箱注册即用；开发者预览，额度限本人工作区'
kyc_level: none
identity_requirement: email
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 邮箱注册即可、无需绑卡；$50 为一次性新手额度，用完要充值；官方文档写明直接点名单个模型需付费或推广（promotional）额度，想稳吃新手额度就走默认 Router；仍在开发者预览期，规则与模型清单可能变。
steps:
- 打开 arena.ai 注册账号并完成邮箱验证，进入 platform.arena.ai 控制台
- 设置页确认出现 $50.00 starter funds
- 跑官方那条 curl 安装脚本，或手动在 Keys 页建 API key，按 OpenAI／Anthropic 兼容地址填入 Claude Code、Codex、OpenCode
- 发一条短请求，在 Usage 页确认扣费与余额
risk: 额度数额以注册后设置页实际显示为准：有人注册即有、也有人被要求等待审核；点名单个模型不走新手额度，只能走 Router；开发者预览期政策随时变；请求经 Arena 服务器转给模型方，涉密代码别用。
source_url: https://linux.do/t/topic/3235334
source: Arena 官方文档 platform.arena.ai/docs（OpenAI／Anthropic 兼容地址、coding-router-preview 路由、直接调用单模型需付费或推广额度）+ linux.do 2026-11-24 帖（注册即用、$50 以设置页显示为准，跟帖有人反映部分账号需排队审核）+ kkzui 2026-11-24 教程（设置页 $50.00 starter funds、免绑卡、首充 $250 翻倍）
last_verified: '2026-11-26'
verified: true
draft: false
title_en: '[Global] Arena AI gives new accounts $50: Claude 5.5 and GPT-6 at list price, no card'
value_en: $50 starter credit
highlight_en: A new account shows $50.00 in starter funds with no card; the default Arena Router plugs straight into Claude Code, Codex and OpenCode at the vendors' own list prices, with no markup
regions_en: '[Global] Sign up with an email and start; developer preview, credit tied to your own workspace'
conditions_en: An email account is enough and no card is needed; the $50 is one-off starter credit and ends when spent; the docs say calling one named model directly requires paid or promotional funds, so stay on the default Router to use starter credit; still a developer preview, so rules and the model list can change.
risk_en: 'The amount is whatever your own settings page shows: some accounts start at once, others were asked to wait for review; named single models do not draw on starter credit and need the Router; policies can change during the preview; requests pass through Arena''s servers to the model vendor, so do not send confidential code.'
body_en: Arena (arena.ai) is a gateway that fronts frontier models such as Claude, GPT and Gemini at the vendors' list prices, with its console at platform.arena.ai. A new account shows $50.00 in starter funds on the settings page, and the first request starts drawing on it without any card on file. The official Quickstart ships a curl script that finds Claude Code, Codex and OpenCode on your machine, opens a browser to approve the connection, then creates an API key and writes the model menus. The default model is coding-router-preview, where Arena Router picks a model per request; you can also connect by hand through the OpenAI-compatible https://api.arena.ai/v1 or Anthropic-compatible https://api.arena.ai endpoints.
steps_en:
- Sign up at arena.ai, verify the email and open the console at platform.arena.ai
- Check that the settings page shows $50.00 in starter funds
- Run the official curl setup script, or create an API key on the Keys page and point Claude Code, Codex or OpenCode at the OpenAI or Anthropic compatible base URL
- Send a short request and confirm the charge and balance on the Usage page
source_en: Arena official docs at platform.arena.ai/docs (OpenAI and Anthropic compatible base URLs, coding-router-preview routing, direct single-model calls need paid or promotional funds) + linux.do post of 2026-11-24 (works on signup, $50 is what the settings page shows, some replies report waiting for review) + kkzui tutorial of 2026-11-24 (settings page shows $50.00 starter funds, no card, first top-up of $250 is doubled)
brand_en: Arena AI
---
Arena（arena.ai）是聚合 Claude、GPT、Gemini 等前沿模型、按厂商官方价直连的网关，控制台在 platform.arena.ai。新账号注册后设置页显示 $50.00 starter funds，发出第一条请求就开始扣这笔额度，全程不必绑卡。官方 Quickstart 给一条 curl 脚本：自动识别本机已装的 Claude Code、Codex、OpenCode，浏览器授权后建 API key 并写入模型菜单；默认模型是 coding-router-preview（Arena Router 按每次请求自动挑模型），也能以 OpenAI 兼容 https://api.arena.ai/v1 或 Anthropic 兼容 https://api.arena.ai 手动接入。
