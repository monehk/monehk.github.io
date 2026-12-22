---
title: '[美区/加区]CALL-E：让你的AI助手代打真实电话（新用户100免费额度）'
url: call-e-free-credits
category: ai
link: https://www.heycall-e.com/
domain: heycall-e.com
brand: CALL-E (AI Rudder)
value: 100 credits（≈$1，约 15 通 30 秒电话）
value_num: 1
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 把「得打个电话」的事交给 ChatGPT / Claude / Muse / Claude Code：它先出通话计划，你确认后拨真实美加号码，穿过语音菜单与等待，回传摘要、逐字稿和结构化结果。
regions: '[美/加区] 拨号目的地为美国、加拿大真实号码；另有约20国国际号码主要供开发测试'
kyc_level: none
start: '2026-11-11'
end: ''
conditions: 新账号一次性100 credits；按秒计费：美加外呼Goal模式约$0.0148/10秒模型费+$0.02/分钟线路费（30秒约$0.06），一次性调用约$0.0296/10秒+$0.04/分钟（30秒约$0.13）；准备阶段即使没接通也可能消耗credits；只外呼不接听；拨往美加以外主要供开发测试，正式用需自备SIP线路。
steps:
- 在支持 MCP 的 AI 助手或编码 agent 里装上官方 calle skill（或直接用 API/SDK），登录后自动建立 CALL-E 账号与 100 credits
- 用日常语言说需求：「周五 19 点两人位，订在 Bella's Bistro，问有没有停车位」
- 它补齐缺失信息（打给谁、你的名字、什么算办成），给出通话计划让你确认
- 确认后它拨号、按键导航语音菜单、等待接通，通话中可以随时接手或追加指令
- 结束查看摘要、逐字稿和结构化结果；需要时可排程或批量外呼
risk: 100 credits 只够少量试打，真正的智能体体验要自己充值；计费=模型费+线路费，规划阶段没用上电话也可能扣额度；AI 会在电话里表明自己是助手，部分商家会拒接；涉及预约、退订、付款授权时务必先看清它的通话计划；中国大陆等地区能否注册与拨号以官网/登录页为准（待核实）。
source_url: https://www.producthunt.com/products/call-e
source: CALL-E 官方站 FAQ 与 llms.txt（2026-11-19 核验）+ Product Hunt 发布页（2026-11-11 日榜第 3）
last_verified: '2026-11-19'
verified: true
draft: false
title_en: '[US/CA] CALL-E: your AI assistant dials real phone calls (100 free credits for new users)'
value_en: 100 credits (≈$1, about 15 thirty-second calls)
highlight_en: 'Hand the "I''ll have to call them" errands to ChatGPT / Claude / Muse / Claude Code: it plans the call, you confirm, it dials a real US or Canadian number, gets through phone menus and hold, then brings back a summary, the transcript and a structured result.'
regions_en: '[US/CA] Dials real US and Canadian numbers; about 20 other countries are mainly for developer testing'
conditions_en: 100 one-time credits for new accounts; per-second billing where a US or Canadian Goal call costs about $0.0148 per 10 seconds of model time plus $0.02 a minute of line time (about $0.06 for 30 seconds), or $0.0296 per 10 seconds plus $0.04 a minute for one-off calls (about $0.13 for 30 seconds); preparation can spend credits even if the call never connects; outbound only, no answering; numbers outside the US and Canada are mainly for testing, with production needing your own SIP trunk.
risk_en: 100 credits buy only a few trial calls — a real test needs a top-up. Billing combines model and carrier fees, and planning can burn credits even when no call happens. The AI tells the person on the line it is an assistant, and some businesses refuse such calls. Before letting it book, cancel or pay, read the call plan it shows you. Whether you can sign up from mainland China and similar regions is not documented — check the site or login page.
body_en: 'A calling agent from Singapore''s AI Rudder launched in November 2026 that only makes outbound calls: install the official calle skill in an existing assistant (ChatGPT, Claude, Muse, OpenClaw, Hermes and others) or a coding agent (Claude Code, Codex, Cursor), or reach it over MCP, TypeScript, Python, REST or WhatsApp, describe the job and it plans the call — whom to ring, when, in which language and what counts as success — asking for missing details and showing the plan for confirmation before dialling. It handles real people, voicemail, holds, transfers, muting and interruptions, navigates phone menus by keypad (IVR) and returns a summary, a full transcript and a structured result validated against your schema with quotes and confidence. It schedules and batches. Typical jobs are reservations, rescheduling, quotes, stock checks, cancellations and reaching a human. New accounts get 100 credits, which the company puts at roughly US$1, a usage allowance rather than a fixed number of calls.'
steps_en:
- Install the official calle skill in an MCP-capable assistant or coding agent (or use the API/SDK) and sign in — a CALL-E account with 100 credits is created automatically
- 'Ask in your own words: "Book a table for two at 7 PM Friday at Bella''s Bistro and ask about parking"'
- It fills the gaps (who to call, the name for the booking, what counts as done) and shows you the call plan
- Confirm, and it dials, presses through the phone menu and waits on hold; you can take over or add instructions mid-call
- Read the summary, transcript and structured result afterwards; schedule or batch calls when you need many
source_en: CALL-E official site FAQ and llms.txt (checked 2026-11-19) plus the Product Hunt launch page (No. 3 on the 2026-11-11 daily leaderboard)
---
AI Rudder（新加坡）2026-11推出的「打电话」智能体，只做外呼：在已有AI助手（ChatGPT、Claude、Muse、OpenClaw、Hermes等）或编码agent（Claude Code、Codex、Cursor）装官方calle skill，或走MCP/TypeScript、Python SDK/REST API/WhatsApp，说清要办的事，它就规划通话：打给谁、什么时间、用什么语言、办到什么程度算成功；缺信息先问你，给出通话计划让你确认后才拨号。接通后处理真人应答、语音信箱、等待、转接、静音与插话，也能听语音菜单按键导航（IVR），结束后回传摘要、完整逐字稿与按你schema校验过的结构化结果（带原文引证与置信标签）。可排程、可批量。典型用途：订位、改约、问报价、查库存、退订、找人工客服。新账号送100 credits（官方称约US$1），credits是「用量额度」，不等于固定通话数。
