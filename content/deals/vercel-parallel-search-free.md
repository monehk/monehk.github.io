---
title: '[全球]Vercel AI Gateway×Parallel联网搜索：fast模式免费用到2027/1/31'
url: vercel-parallel-search-free
category: ai
link: https://vercel.com/docs/ai-gateway/models-and-providers/web-search
domain: vercel.com
brand: Vercel
value: $0（原价 $5 / 1,000 次请求）
value_num: 20
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: AI Gateway 里的 Parallel 联网搜索，只要在工具配置里把模式设为 fast，就一直免费到 2027-01-31，不用另开 Parallel 账号；eve agent 默认走的也是这个免费模式
regions: '[全球] 有Vercel账号即可，模型token费用照常计'
kyc_level: none
start: '2026-11-18'
end: '2027-01-31'
conditions: 需Vercel账号并在项目启用AI Gateway；只有工具配置显式mode:'fast'的搜索免费，basic/advanced/turbo照常$5/千次；免费搜索全站共享、可能限流，限流时请求不失败也不改按付费重试；免费搜索不计入gatewayToolCalls，但模型token照常收费；2027-02-01起恢复原价；ZDR默认开启，Parallel不保留免费搜索数据也不用于训练。
steps:
- 登录 Vercel，创建或打开项目并启用 AI Gateway Key
- '在 AI SDK 的 tools 里加入 gateway.tools.parallelSearch({ mode: ''fast'' })（或 Chat Completions 的 config 写 mode: fast）'
- 把工具交给任意 AI Gateway 模型调用，搜索按 $0 计费
- 在 AI Gateway 日志里核对搜索未被计费（token 仍计费）
risk: 免的只是搜索调用，模型 token 一分不少；没显式写 fast 就按 $5/千次扣；免费池共享、高峰期会限流；到期后忘改配置会开始计费。
source_url: https://vercel.com/changelog/parallel-web-search-is-free-on-ai-gateway-and-eve-through-january-31
source: Vercel 官方 changelog（2026-11-18）+ AI Gateway Web Search 文档计费说明（2026-11-20 核对）
last_verified: '2026-11-20'
verified: true
draft: false
title_en: '[Global] Vercel AI Gateway x Parallel web search: fast mode free until 2027-01-31'
value_en: $0 (normally $5 per 1,000 requests)
highlight_en: Parallel web search inside AI Gateway is free through 2027-01-31 as long as you set the tool to fast mode, with no separate Parallel account. eve agents use the free fast mode by default.
regions_en: '[Global] Any Vercel account; model tokens still bill normally'
conditions_en: A Vercel account with AI Gateway enabled; only searches with mode:'fast' set explicitly in the tool config are free, while basic, advanced and turbo stay at $5 per thousand; free searches are shared and may be rate-limited, in which case the request fails over without charging; free search does not count in gatewayToolCalls but tokens still bill; list price returns on 1 February 2027; ZDR is on by default and Parallel keeps no free-search data or trains on it.
risk_en: Only the search call is free; model tokens are charged in full. Without an explicit fast mode you pay $5 per 1,000. The free pool is shared and rate limited at peak times, and forgetting to change the config after the deadline starts billing.
body_en: 'Updated 18 November 2026: Parallel web search in fast mode on AI Gateway is free until 31 January 2027, and Parallel is now the default search tool for the eve agent. It finds relevant pages and returns links and short summaries, filterable by site or publication date, works with any AI Gateway model and needs no separate Parallel API key. Use gateway.tools.parallelSearch({ mode: ''fast'' }) in the AI SDK''s tools, set "mode": "fast" in the config of the vercel:parallel_search tool for Chat Completions, or rely on eve, which defaults to free fast. List price is $5 per 1,000 requests (up to 10 results each, then $1 per 1,000).'
steps_en:
- Sign in to Vercel, create or open a project and enable an AI Gateway key
- 'Add gateway.tools.parallelSearch({ mode: ''fast'' }) to your AI SDK tools (or mode: fast in the Chat Completions tool config)'
- Call it from any AI Gateway model; the search bills at $0
- Confirm in AI Gateway logs that searches were not billed (tokens still are)
source_en: Vercel changelog (2026-11-18) + AI Gateway web search billing docs (checked 2026-11-20)
---
2026-11-18更新：AI Gateway上的Parallel联网搜索fast模式免费开放到2027-01-31，Parallel同时成为eve agent的默认搜索工具。Parallel负责找相关网页并返回链接与短摘要，可按站点或发布日期过滤，支持任意AI Gateway模型，无需单独Parallel API Key。用法：AI SDK把gateway.tools.parallelSearch({mode:'fast'})放进tools；Chat Completions在vercel:parallel_search的config写"mode":"fast"；用eve默认即fast免费。常规价$5/1,000次请求（每次最多10条，超出$1/1,000条）。
