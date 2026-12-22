---
title: '[全球]Prior Labs TabPFN-4-Plus免费API：每日500万计算Token，新号首14天月池2000万'
url: priorlabs-tabpfn-free-api
category: ai
link: https://priorlabs.ai/pricing
domain: priorlabs.ai
brand: Prior Labs
value: 每日500万计算Token，月池500万–2000万
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Prior Labs定价页Free档含最新TabPFN-4-Plus（含Thinking）与Python SDK/REST/MCP：每日500万计算Token，新账号前14天月度池2000万，之后每月500万，按UTC重置，超限直接429。
regions: '[全球] priorlabs.ai，注册建Key即可，Free档无需付费'
kyc_level: none
start: ''
end: ''
conditions: 注册Prior Labs账号并建API Key即可，Free档页面上没有付款要求（是否要绑卡待核实）；额度按账号计，每日与每月双池，UTC零点与每月1日重置；月度池新号前14天2000万、之后500万，当月已用继续计入；免费额度用尽不转按量，直接429；免费档可商用（官方FAQ：API在服务条款内允许商业用途），私有云／本地部署商用才需授权。
steps:
- 在priorlabs.ai注册账号，进入platform控制台
- 创建API Key，装tabpfn_client或直接调REST
- 调TabPFN-4-Plus（model_version="v4"），Thinking与预测共用Token池
- 在Usage页看每日/每月余量，到70%会收到提醒邮件
risk: '额度按计算量计、不是字数，大数据集或高 n_estimators 很快用完；429 后只能等重置，没有按量兜底；额度没满也可能被分钟级限速；新号 2000 万只是前 14 天的临时月池。'
source_url: https://priorlabs.ai/pricing
source: Prior Labs定价页 priorlabs.ai/pricing（2026-12-09复读：Free档含最新TabPFN-4-Plus与Thinking、Python SDK／REST API／MCP、Discord社群支持；额度用光「Requests get rejected until the limit resets」，每天与每月各重置一次；FAQ写明Free档API在服务条款内可商用）+ 官方计量文档 docs.priorlabs.ai/api-reference/metering（2026-12-09复读：每日500万、新号前14天月度池2000万、之后500万、每月1日UTC零点重置、单次最低1万Token、429注明撞的是哪一项额度与何时重置、70%发提醒邮件、用量额度与每分钟／每小时限速分开、账号可有自定义限额）
last_verified: '2026-12-09'
verified: true
draft: false
title_en: '[Global] Prior Labs TabPFN-4-Plus: 5M free tokens daily (new accounts get 20M for 14 days)'
value_en: 5M compute tokens a day, 5M-20M monthly pool
highlight_en: 'Prior Labs'' Free plan includes the latest TabPFN-4-Plus with Thinking, the Python SDK, REST API and MCP: 5 million compute tokens a day, a 20 million monthly pool for the first 14 days on a new account and 5 million a month after that, resetting on UTC, with HTTP 429 when you exceed either budget.'
regions_en: '[Global] priorlabs.ai, sign up and create an API key; the Free plan needs no payment'
conditions_en: Register a Prior Labs account and create an API key; the Free plan page asks for no payment, and whether a card is needed is unconfirmed. Limits are per account, daily and monthly, resetting at midnight UTC and on the 1st; the monthly pool is 20 million for the first 14 days on a new account and 5 million after that, with tokens already used that month still counting; running out does not switch to paid usage, it returns 429. The FAQ allows commercial use of the API on the Free plan within the terms; commercial private-cloud or on-premise deployment needs a licence.
risk_en: 'The allowance counts compute, not characters, so large datasets or high n_estimators drain it fast, with a minimum charge per call; after a 429 you wait for the reset with no paid fallback; per-minute limits can bite even with quota left; the new-account twenty million is a 14-day pool.'
body_en: 'Prior Labs'' metering docs: predictions and Thinking fits draw on the same daily and monthly token budgets, and TabPFN-4 standard predictions share the pool with Thinking. Defaults are 5,000,000 tokens a day (midnight UTC) and 5,000,000 a month; a new standard account gets a 20,000,000 monthly pool for the first 14 days, then 5,000,000, with tokens already used that month still counting. The estimated cost is reserved up front and the unused part returned, the minimum is 10,000 tokens per operation, and exceeding either remaining budget returns HTTP 429 with the reset time; a warning email goes out at 70%. The Free plan covers TabPFN-4-Plus with Thinking, the Python SDK, REST API and MCP.'
steps_en:
- Register at priorlabs.ai and open the platform console
- Create an API key and install tabpfn_client or call the REST API
- Call TabPFN-4-Plus with model_version="v4"; Thinking shares the same token pool
- Watch daily and monthly usage on the Usage page; a warning email arrives at 70%
source_en: 'Prior Labs pricing page priorlabs.ai/pricing (read again 9 December 2026: the Free plan includes the latest TabPFN-4-Plus with Thinking, the Python SDK, REST API and MCP plus Discord support, and requests are rejected until the limit resets; the FAQ allows commercial API use on Free) plus the official metering docs at docs.priorlabs.ai/api-reference/metering (read again 9 December 2026: 5M daily, a 20M monthly pool for the first 14 days then 5M, reset at midnight UTC on the 1st, a 10,000-token minimum per operation, HTTP 429 naming the limit and its reset time, a warning email at 70%, usage budgets separate from per-minute and per-hour rate limits, custom account limits possible)'
brand_en: Prior Labs
---
官方计量文档：预测与Thinking共用同一份每日/每月Token预算，TabPFN-4标准预测与Thinking吃同一个池。默认每日500万计算Token（UTC零点重置）、每月500万；新标准账号前14天月度池2000万，之后回落500万，当月已用继续计入。预估费用先占用预算、结算多退，单次最低1万Token；超出任一剩余预算即返回HTTP 429并注明重置时间，用量到70%发提醒邮件。Free档可用TabPFN-4-Plus（含Thinking）、Python SDK、REST API与MCP。
