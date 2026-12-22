---
title: "DeepSeek API 缓存省钱：前缀写法与峰谷算账"
url: deepseek-api-context-caching
description: "DeepSeek API 默认开启硬盘缓存，命中部分 deepseek-flash 只收未命中价的 2%。按官方文档写清固定前缀和变量怎么排、usage 里 hit 与 miss 两个字段怎么看、高峰与非高峰时段怎么算账，附一笔 1,000 次请求的示例，以及冷缓存、清理和短提示词的限制。"
lang: both
category: ai
date: 2026-12-08
verified: 2026-12-08
draft: false
read_note: "DeepSeek 官方定价页与 Context Caching 文档，2026-12-08 读取；价格按官方美元价，算账为示例估算。"
title_en: "DeepSeek API Caching: Prefix Layout and Peak Math"
description_en: "DeepSeek's disk cache is on by default, and cached input on deepseek-flash costs 2% of the uncached price. How to order the prompt, read the hit and miss fields, and time jobs off-peak."
answer_en: "DeepSeek's disk cache is on by default with no sign-up and no storage fee, and a request only hits it when it fully matches a stored prefix unit, so fixed instructions go first and variables last. Cached input on deepseek-flash costs 2% of the uncached price; confirm with prompt_cache_hit_tokens and prompt_cache_miss_tokens in the response's usage field, and run batch jobs off-peak, where every rate halves. Checked 8 December 2026."
read_note_en: "DeepSeek's official pricing page and Context Caching docs, read 8 Dec 2026; prices are the official USD rates and the cost example is an estimate."
body_en: |
  DeepSeek's API turns on disk-based context caching for every user by default, with no code change or extra parameter. When the start of a request matches an earlier request and that part is already in the cache, it is billed as a cache hit: on deepseek-flash a hit costs 2% of the miss price. If your bill hasn't dropped, the usual reasons are changing content at the front of the prompt, or ignoring peak hours. Each point below follows DeepSeek's official docs.

  ## The short answer: fixed content first, variables last

  - **On by default**: Caching needs no sign-up or parameter, and the docs mention no write or storage fee. See Step 1.
  - **How a hit works**: A later request has to fully match a cache prefix unit already stored; any difference at the start means that unit doesn't count. See Steps 2 and 3.
  - **How to confirm**: Read prompt_cache_hit_tokens and prompt_cache_miss_tokens in the response's usage. See Step 4.
  - **Add off-peak**: Every rate halves outside peak hours, so run batch jobs then. See Steps 1 and 5.

  ## Step 1: know the prices and the peak hours

  Prices are USD per million tokens, off-peak first with the peak rate in brackets.

  - **deepseek-flash**: Cache-hit input $0.003 ($0.006); cache-miss input $0.15 ($0.30); output $0.6 ($1.2). A hit costs 2% of a miss.
  - **deepseek-v4-pro**: Cache-hit input $0.022 ($0.044); cache-miss input $0.66 ($1.32); output $1.98 ($3.96). A hit costs about 3.3% of a miss.
  - **Peak hours**: Monday to Friday, 01:00–04:00 and 06:00–10:00 UTC, excluding Chinese public holidays.
  - **Off-peak**: Every other hour is half price, including weekends and Chinese public holidays in full.

  > [!NOTE]
  > **Prices change**: DeepSeek reserves the right to adjust prices, so check the pricing page again before launching or running a big batch.

  ## Step 2: how a prefix unit has to match

  The docs say each cached prefix is an independent, complete unit, and a later request only hits if it fully matches one. Units are stored in these cases:

  - **Request boundaries**: Each request leaves one unit at the end of the user input and one at the end of the model output. In a multi-turn chat, a second turn that carries the whole first turn and adds to it hits the first turn's unit.
  - **Common-prefix detection**: When the system sees several requests starting the same way, it stores that shared start as its own unit.
  - **Fixed intervals**: For long inputs or outputs, the system cuts units at fixed token intervals, so a long prefix isn't left uncacheable just because it never reaches an end.

  > [!WARNING]
  > **Same start, different endings: the first two miss**: In the official example, two requests with the same system prompt and document but different questions both miss; once the shared prefix is detected, the third one hits. Don't budget on "only the first call misses".

  ## Step 3: how to order the prompt

  - **Fixed content first**: Put the role, long rules, output format, examples and any long document you query repeatedly at the very start of messages, word for word the same every time.
  - **Variables last**: User IDs, timestamps and this call's question change every time, so put them in the last user message, never at the start of the system prompt.
  - **Carry chat history unchanged**: Send earlier messages exactly as they were and append; don't edit the system prompt mid-chat or insert fresh retrieval results into the middle of the history.
  - **Keep tool definitions identical**: With Tool Calls, send the same tools in the same order every time (not stated separately in the docs; inferred from the prefix-match rule).

  ## Step 4: confirm hits in usage

  DeepSeek adds two fields to usage in each response:

  - **prompt\_cache\_hit\_tokens**: Input tokens in this request served from cache, billed at the hit rate.
  - **prompt\_cache\_miss\_tokens**: Input tokens in this request not served from cache, billed at the miss rate.
  - **Hit rate**: Divide hits by hits plus misses. Log both fields; if several requests with the same prefix still show 0 hits, check the prefix for timestamps, IDs or other changing values.

  ## Step 5: do the maths and pick your hours

  An estimate on deepseek-flash: 1,000 requests, each with a 10,000-token fixed prefix, 500 variable tokens and 500 output tokens.

  - **Peak, no hits**: 10.5M input tokens × $0.30 = $3.15, plus 0.5M output × $1.2 = $0.60, about $3.75 in total.
  - **Off-peak, no hits**: $1.575 input plus $0.30 output, about $1.88; off-peak alone halves the bill.
  - **Off-peak, prefix hits from the third call**: 9.98M hit tokens × $0.003 ≈ $0.03, 0.52M miss tokens × $0.15 = $0.078, output $0.30, about $0.41 in total, roughly 89% less than the first case.
  - **Where the saving is**: Input falls from $3.15 to about $0.11; output isn't cached, so the higher the hit rate, the more of the bill is output.

  > [!NOTE]
  > **This is the best case**: Caching is best-effort and DeepSeek doesn't promise 100% hits; real rates depend on prefix length, request frequency and how soon idle caches are cleared. High hit rates in third-party tests come from their own conditions and don't carry over.

  ## Cold caches and short prompts

  - **A cold start always misses**: The first requests for a new prefix pay the miss rate; if every call has different content and ends after one question, caching won't help much.
  - **Building takes seconds**: The docs say a cache takes seconds to build, so a burst of concurrent calls with the same prefix may miss at first.
  - **Caches are cleared**: Unused caches are removed automatically, usually within a few hours to a few days; come back after a long gap and you may start cold again.
  - **Short prompts save little**: When the fixed prefix is short, a hit saves very little; the docs give no minimum length, and the 64-token granularity quoted online isn't in the current docs (unverified).
  - **Output isn't cached**: The cache only matches the input prefix; output is generated fresh and still varies with temperature and other settings.

  ## FAQ

  - **Do I need to turn it on or pay extra?**: No. Caching is on for everyone, hits and misses are counted and billed separately in usage, and no write or storage fee is mentioned.
  - **Why do I get 0 hits with the same system prompt?**: Usually something in the prefix changes; requests with the same start and different endings miss on the first two calls anyway; or the gap was long enough for the cache to be cleared.
  - **When is it cheapest to run?**: Off-peak: outside 01:00–04:00 and 06:00–10:00 UTC on weekdays, plus all weekends and Chinese public holidays, when every rate is half the peak rate.

  ## Caveats and open questions

  - **Official prices rule**: Prices here are the USD rates on the official pricing page on 8 Dec 2026; the Chinese pricing page may quote CNY.
  - **Minimum cache length**: The current docs don't give a minimum cacheable length or the token size of the fixed intervals (unverified).
  - **DeepSeek on other platforms**: Whether third-party platforms serving DeepSeek models cache, and how they bill it, depends on each platform's own pages.

  ## Related on CLMOW

  To try DeepSeek without paying first, start with the free third-party DeepSeek endpoints we list; allowances and limits are on each entry page.

  - [Kado free LLM API: DeepSeek-V4.1-Flash, 2M tokens a day](/en/d/kado-free-deepseek-v41-flash-api/): Permanently $0 with no card, capped per user per day.
  - [Fortytwo: DeepSeek V4.1 Flash free](/en/d/fortytwo-deepseek-v4-1-flash-free/): $0 calls with 1M context.
  - [9 APIs, with or without a card](/en/guides/free-ai-api-credits/): Allowances, card checks and expiry →

  ## Sources and references

  - [Models & Pricing](https://api-docs.deepseek.com/quick_start/pricing/): Hit, miss and output prices for deepseek-flash and deepseek-v4-pro, and peak hours.
  - [Context Caching](https://api-docs.deepseek.com/guides/kv_cache): How prefix units are stored and matched, the usage fields, build time and clearing.
deals:
  - kado-free-deepseek-v41-flash-api
  - fortytwo-deepseek-v4-1-flash-free
  - openference-glm-deepseek-free-models
  - workbuddy-deepseek-v41-flash-free
related_guides:
  - free-ai-api-credits
---
DeepSeek API 的上下文硬盘缓存对所有用户默认开启，不用改代码、不用加参数。请求开头和之前的请求重合、且重合部分已经写入缓存时，这部分按「缓存命中」计价：deepseek-flash 命中价是未命中价的 2%。账单没降下来，多半是提示词把会变的内容放在了前面，或者没算清峰谷时段。下面按 DeepSeek 官方文档逐条说明。

## 先说结论：固定内容放前面，变量放最后

- **默认开启**：缓存不用申请、不用传参数，官方没写缓存写入或存储费用。见「第一步」。
- **怎么命中**：后一次请求要完整匹配一个已写入缓存的前缀单元，开头任何一处不同，这一段就不算命中。见「第二步」「第三步」。
- **怎么确认**：看返回 usage 里的 prompt_cache_hit_tokens 和 prompt_cache_miss_tokens。见「第四步」。
- **再叠加错峰**：非高峰时段所有单价减半，批量任务放到非高峰跑。见「第一步」「第五步」。

## 第一步：先看清价格与峰谷时段

以下为每 100 万 tokens 的美元价，先写非高峰价，括号里是高峰价。

- **deepseek-flash**：缓存命中输入 $0.003（$0.006）；未命中输入 $0.15（$0.30）；输出 $0.6（$1.2）。命中价是未命中的 2%。
- **deepseek-v4-pro**：缓存命中输入 $0.022（$0.044）；未命中输入 $0.66（$1.32）；输出 $1.98（$3.96）。命中价约为未命中的 3.3%。
- **高峰时段**：周一至周五 UTC 01:00–04:00 和 06:00–10:00，即北京时间 09:00–12:00 和 14:00–18:00，中国法定节假日除外。
- **非高峰时段**：其余时间都按半价，包括周末和中国法定节假日全天。

> [!NOTE]
> **价格会变**：官方写明保留调价权利，上线或批量跑任务前再看一眼定价页。

## 第二步：搞懂前缀单元怎么匹配

官方文档说，每个缓存前缀是一个独立、完整的单元，后续请求必须完整匹配某个单元才算命中。单元在这几种情况下写入：

- **请求边界**：每次请求会在用户输入结束处和模型输出结束处各留一个单元。多轮对话里，第二轮带着完整的第一轮内容再追加，就能命中第一轮的单元。
- **公共前缀检测**：系统发现多次请求有共同开头时，会把这段公共前缀单独存成一个单元。
- **固定间隔**：输入或输出很长时，系统按固定 token 间隔切出单元，避免长前缀因为一直到不了结尾而完全没法缓存。

> [!WARNING]
> **开头相同、结尾不同的请求，前两次都不命中**：官方示例里，前两次请求的 system 加文档相同、问题不同，都没有命中；系统识别出公共前缀后，第三次才命中。所以不要只按「第一次未命中、之后都命中」来估算。

## 第三步：按这个顺序排提示词

- **固定内容放最前**：system 里的角色设定、长规则、输出格式、示例，以及要反复问的长文档，放在 messages 的最前面，每次逐字不变。
- **变量放最后**：用户 ID、时间、本次的问题这类每次都变的内容，放在最后一条 user 消息里，不要写进 system 开头。
- **多轮对话原样带上历史**：每轮把之前的消息原封不动带上再追加，不要中途改 system，也不要把新检索到的内容插进历史中间。
- **工具定义保持一致**：用 Tool Calls 时，工具列表每次保持同样的顺序和内容（官方文档没单独写，按前缀匹配规则推断）。

## 第四步：用 usage 两个字段确认命中

DeepSeek 在返回的 usage 里加了两个字段：

- **prompt\_cache\_hit\_tokens**：本次输入里命中缓存的 token 数，按命中价计费。
- **prompt\_cache\_miss\_tokens**：本次输入里没命中的 token 数，按未命中价计费。
- **命中率**：用 hit 除以 hit 加 miss。把这两个字段记进日志，连续几次相同前缀的请求 hit 仍是 0，先查前缀里有没有混进时间、ID 这类会变的内容。

## 第五步：算一笔账，决定跑在哪个时段

示例估算，模型用 deepseek-flash：跑 1,000 次请求，每次 10,000 tokens 固定前缀、500 tokens 变量、输出 500 tokens。

- **高峰、完全不命中**：输入 1,050 万 tokens × $0.30 = $3.15，输出 50 万 × $1.2 = $0.60，合计约 $3.75。
- **非高峰、不命中**：输入 $1.575，输出 $0.30，合计约 $1.88，错峰本身省一半。
- **非高峰、前缀从第三次起命中**：命中 998 万 × $0.003 ≈ $0.03，未命中 52 万 × $0.15 = $0.078，输出 $0.30，合计约 $0.41，比第一种少约 89%。
- **省在哪**：输入从 $3.15 降到约 $0.11；输出不受缓存影响，命中率越高，账单里输出的占比越大。

> [!NOTE]
> **示例只是理想情况**：缓存是尽力而为，官方不保证 100% 命中；实际命中率取决于前缀多长、请求多密、前缀多久不用就被清掉。网上评测给出的高命中率是特定测试条件下的结果，不能直接套用。

## 冷缓存和短提示词的限制

- **冷启动必然未命中**：新前缀的最初请求按未命中价计费；每次内容都不一样、只问一次就结束的业务，缓存帮助不大。
- **写入要几秒**：官方写明缓存构建需要几秒钟，短时间内并发打出的同前缀请求，前几条可能来不及命中。
- **会被清理**：缓存不再使用后会自动清除，通常在几小时到几天内；隔得久再发，可能又是冷启动。
- **短提示词省不了多少**：固定前缀本身很短时，命中省下的钱也很少；官方文档没写最小长度，网上流传的 64 tokens 粒度在当前文档里找不到（待核实）。
- **不影响输出**：缓存只匹配输入前缀，输出仍按 temperature 等参数重新生成，内容可能每次不同。

## 常见问题

- **要额外开启或付费吗？**：不用。缓存对所有用户默认开启，命中和未命中在 usage 里分开计数、分开计价；官方没写写入或存储费用。
- **为什么同样的 system，hit 还是 0？**：常见原因是前缀里混进了会变的内容；开头相同结尾不同的请求前两次本来就不命中；或者间隔太久，缓存已被清理。
- **什么时候跑最便宜？**：非高峰时段，即工作日北京时间 12:00–14:00 和 18:00 到次日 09:00，以及周末和中国法定节假日全天，所有单价都是高峰的一半。

## 提醒与待核实

- **价格以官方为准**：本文价格为 2026-12-08 官方定价页的美元价，中文定价页可能以人民币标价。
- **最小缓存长度**：官方当前文档没写最小可缓存长度和固定间隔的具体 token 数（待核实）。
- **其他平台的 DeepSeek**：第三方平台转发的 DeepSeek 模型是否有缓存、怎么计价，以各平台自己的页面为准。

## 站内相关

不想直接付费，可以先用站内收录的第三方免费 DeepSeek 接口试水，额度和限制见各条目页。

- [Kado 免费 LLM API：DeepSeek-V4.1-Flash 每天 2M tokens](/d/kado-free-deepseek-v41-flash-api/)：永久 $0、不绑卡，每用户每天有上限。
- [Fortytwo 免费调 DeepSeek V4.1 Flash](/d/fortytwo-deepseek-v4-1-flash-free/)：$0 调用，100 万上下文。
- [9 家模型与搜索 API：免卡 5 家、需卡或实名 4 家](/guides/free-ai-api-credits/)：逐家写清额度、绑卡与有效期 →

## 来源与参考

- [Models & Pricing](https://api-docs.deepseek.com/quick_start/pricing/)：deepseek-flash 与 deepseek-v4-pro 的命中、未命中与输出价，峰谷时段。
- [Context Caching](https://api-docs.deepseek.com/guides/kv_cache)：前缀单元的写入与命中规则、usage 字段、构建时间与清理。
