---
title: "OpenCode 免费模型：13 款内置限免对照"
url: opencode-free-models
description: "OpenCode 内置 13 款限免模型，另有 OpenRouter、NIM、Groq 与本地 Ollama 兜底；按 RPM、RPD 对比限额，写清哪条会留存数据。"
category: ai
date: 2026-12-04
verified: 2026-12-04
modified: 2026-12-05
draft: false
read_note: "各平台官方文档，2026-12-04 读取；标「常见反馈」的未经官方确认，未写明的汇总在「提醒与待核实」。"
title_en: "OpenCode Free Models: 13 Built-in and Free APIs"
description_en: "OpenCode ships 13 free models, with OpenRouter, NVIDIA NIM, Groq and local Ollama as backups. Limits by RPM, RPD and TPD, and which free tiers keep your data."
answer_en: "OpenCode ships 13 models marked Free inside the client, all free for a limited time and only inside OpenCode, so they are the easiest thing to start with. For something without an end date, OpenRouter's :free models, NVIDIA NIM, Groq's free plan and the Gemini API free tier are rate-limited, and local Ollama has no cap beyond your hardware. Free models can disappear any day and some keep your data during the free period, so keep company code and secrets off them and hold a paid API in reserve."
read_note_en: "Each provider's official docs, read 4 Dec 2026; items marked as common reports aren't confirmed by the provider, and anything not stated is collected under Caveats and open questions."
body_en: |
  OpenCode is an open-source AI coding agent for the terminal. It ships a set of limited-time free models and can connect to almost any model provider with /connect. There are three ways to run it for free: the built-in free models, the free tiers of hosted APIs, and models running on your own machine.

  ## The short answer: built-in first, one free API as backup

  - **Easiest**: Install OpenCode and pick a model marked Free in /models. The official table listed 13 on 8 Dec 2026, all free for a limited time and only inside the OpenCode client.
  - **Longer-term free**: OpenRouter's :free models, NVIDIA NIM, Groq's Free plan and the Gemini API free tier are rate-limited but have no end date; local Ollama has no cap beyond your hardware.
  - **The big catch**: Free models can disappear any day and some keep your data during the free period. Keep company code and secrets off free tiers, and hold a pay-as-you-go API in reserve for work that matters.

  ## Step 1: read the limit names first, RPM, RPD and TPD

  Free tiers almost all limit by these measures, and a coding agent fires many requests per task.

  RPM is requests per minute, RPD requests per day, and TPM / TPD tokens per minute / per day. A coding agent sends a stream of requests as it reads files, edits code and calls tools, so a 50-a-day cap can be gone after one or two tasks. Check RPD and TPD first, then RPM.

  - **Limited-time free**: OpenCode's built-in Free models and launch promotions: nothing else to sign up for, but they can turn paid or vanish at any time.
  - **Standing free tiers**: OpenRouter, NIM, Groq, Gemini, Cloudflare and Zhipu's Flash models: no end date, capped by RPM, RPD, TPD or a daily allowance, and the rules still change.
  - **One-off credit**: New-user grants such as Volcengine Ark's: gone once spent, fine for a trial, not for everyday use.
  - **Local models**: Ollama runs on your own computer with no request cap; the cost is VRAM, RAM and model size.

  ## Step 2: seven free routes from global providers

  Ordered from easiest to set up; the sign-up notes tag lists what each provider asks for, and anything still unconfirmed is collected under Caveats and open questions.

  - **[OpenCode built-in free models](/en/d/opencode-zen-free-models/)**: Free allowance: 13 limited-time free models; Limits: OpenCode client only; 7 of them, Big Pickle included, retain data while free; Sign-up notes: Login requirement not stated
  - **[OpenRouter :free models](/en/d/openrouter-qwen4-max-free/)**: Free allowance: $0 on any :free model; Limits: 20 a minute; 50 a day under 10 credits bought, 1,000 a day at 10+; Sign-up notes: Account and API key
  - **NVIDIA NIM**: Free allowance: Free prototyping, OpenAI-compatible; Limits: Most models up to 40 a minute, no card; Sign-up notes: No card; phone check not stated
  - **Groq Free**: Free allowance: gpt-oss-120b, gpt-oss-20b, qwen3.8-27b; Limits: Each 30 RPM, 1K RPD, 8K TPM, 200K TPD; Sign-up notes: No payment on the Free plan
  - **Gemini API free tier**: Free allowance: Gemini 4 Hydrogen, 3.8 Flash and three more; Limits: 4 Carbon/Neon/Argon and 3.1 Pro Preview aren't free; free-tier content helps improve Google products; Sign-up notes: Not offered in China or Hong Kong; some projects need verification
  - **Cloudflare Workers AI**: Free allowance: 10,000 Neurons a day; Limits: DeepSeek, GLM and Kimi need a paid plan; Sign-up notes: Cloudflare account
  - **Ollama local models**: Free allowance: Unlimited on your own machine; Limits: Bound by your VRAM and RAM; Ollama's cloud models are paid; Sign-up notes: No account for local models

  ## Step 3: three free offers from China-based providers

  Most China-based platforms ask for a phone number and real-name ID checks; DeepSeek isn't free and is listed as a pay-as-you-go reference.

  Allowances come from official docs; check each sign-up page for its phone and ID requirements.

  - **ModelScope**: Free allowance: Free API-Inference, OpenAI-compatible; Limits: Points per call 0.5/1/2; 200 a day for logging in, 50 more for linking Aliyun (for now); Sign-up notes: Aliyun account link and real-name ID check
  - **Zhipu BigModel**: Free allowance: GLM-4.7-Flash (200K) and three more Flash models; Limits: Also GLM-4-Flash-250414, GLM-4.6V-Flash, GLM-4.1V-Thinking-Flash; GLM-5.3-Flash is paid; Sign-up notes: BigModel account
  - **Volcengine Ark**: Free allowance: 500k tokens per model for new users; Limits: One-off; activate the model service first; Sign-up notes: Real-name ID check after activation
  - **DeepSeek API (paid reference)**: Free allowance: deepseek-flash input (cache miss) $0.15–0.30/M, output $0.6–1.2/M; Limits: Not free; half price off-peak; Sign-up notes: New-user credit and ID check not stated

  ## Step 4: connect them in OpenCode

  1. Built-in free models: open OpenCode, run /models and pick one marked Free.
  2. Providers already in the catalog (OpenRouter, Groq, DeepSeek and others): run /connect, choose the provider, enter its API key, then pick a model in /models. OpenRouter also reads OPENROUTER\_API\_KEY from the environment.
  3. OpenAI-compatible providers such as NVIDIA NIM (integrate.api.nvidia.com/v1) or ModelScope: add a custom provider under providers in opencode.json with the openai-compatible package, its baseURL and the model IDs.
  4. Local Ollama: run ollama serve and pull a model; OpenCode probes 127.0.0.1:11434 and lists it in /models with no account to connect.
  5. To hide the built-in free models, set OPENCODE\_DISABLE\_FREE\_MODELS=1.

  ## Step 5: pick a setup for how you work

  - **Easy: built-in free models only**: No other sign-ups; rotate through /models and switch when one is removed or hits its limit. Good for trying OpenCode out.
  - **Mixed: built-in, one free API and local**: Use the built-in models day to day, connect one of OpenRouter, Groq or a Zhipu Flash model as backup, and hand small edits to local Ollama to save hosted quota.
  - **Quality first: pay-as-you-go, free as backup**: Make a pay-as-you-go API such as DeepSeek the main model and keep free tiers for minor jobs; the bill stays predictable and a vanished free model can't stall you.

  ## FAQ

  - **Which models are free inside OpenCode?**: The official table listed 13 on 8 December 2026, all free for a limited time and only usable inside the OpenCode client — pick the ones marked Free in /models. The newest, SubQ Savant 1.4 Free, has its own daily request limit, and Tinsel Alpha Free is only offered in some regions. Models come and go, so check the list before relying on one.
  - **What do I do when the built-in freebies run out?**: Add a permanently free API as a fallback: OpenRouter's :free models, NVIDIA NIM and the Groq free tier are rate-limited by requests or tokens but have no end date. For offline work, run Ollama locally.
  - **Can I send company code to a free model?**: Better not. Some models retain data during the free period and your code or keys may feed training. Keep one paid pay-as-you-go API as a backstop for real work and never hand keys to a free tier.

  ## Caveats and open questions

  > [!WARNING]
  > **Stay within the rules**: We don't cover getting around rate limits, mass sign-ups or calling the free models from other tools; those can get an account or IP blocked.

  - **Free models get pulled**: Every free model in OpenCode's table is marked limited-time; common reports say a given model stops being free after weeks or months.
  - **Data retention**: Big Pickle, Tidepool Alpha, Seaglass Alpha, Iceman and Flint 40B retain data while free (Flint 40B for 30 days); Tinsel Alpha keeps data for 30 days and SubQ Savant 1.4 keeps requests for misuse review, though neither is used for training; keep company code, keys and personal data out.
  - **403 and 429 errors**: Common reports: some network or data-centre IPs get a 403 on the built-in free models, and per-IP limits bring 429s sooner. Switch to another API or a local model when it happens.
  - **Context may be shorter**: Common reports say some free variants have shorter context than the paid ones, so large-repo tasks can get cut off.
  - **Not yet confirmed**: Not stated by the providers: whether OpenCode's built-in free models need an OpenCode sign-in, whether NVIDIA NIM asks for a phone check, and DeepSeek's new-user credit and ID check. The shorter-context reports above are also unconfirmed.
  - **Negative OpenRouter balance**: OpenRouter says a negative balance returns 402 even on :free models.
  - **Gemini and Cloud credit**: Google Cloud's $300 new-user credit can't pay for the Gemini API; usage beyond the free tier is billed separately.

  - [Free Token Speed (token-speed-patrol)](https://john-walks-slow.github.io/token-speed-patrol/): A community project that uses GitHub Actions to test free models on OpenRouter, NIM, OpenCode and others on a schedule; not official, and not checked by us.

  ## Related on this site

  - [Free AI API credits in 2026](/en/guides/free-ai-api-credits/): Nine model and search APIs: allowances, card checks and expiry.
  - [Qwen4-Max and Hy4 Flash free endpoints](/en/d/openrouter-qwen4-max-free/): 1M context, $0 API.
  - [Flint 1.1 coding model, free](/en/d/openrouter-flint-v1-1-free/): 262K context, $0 in and out.
  - [TokenRouter free model route](/en/d/tokenrouter-free-model-route/): DeepSeek V4.1 Flash and more for $0, no card.
  - [WorkBuddy: DeepSeek V4.1 Flash free](/en/d/workbuddy-deepseek-v41-flash-free/): Free for two weeks, 1–14 Dec, no credits used.
  - [WorkBuddy: Hy4 Flash free](/en/d/workbuddy-hy4-flash-free-nov2026/): A 16–30 Nov promotion, now ended; kept for reference.
  ## Sources

  - [Console Models](https://opencode.ai/docs/console/models/): Free model list, limited-time notes, data retention and OPENCODE\_DISABLE\_FREE\_MODELS.
  - [Providers](https://opencode.ai/docs/providers/): /connect, /models, custom OpenAI-compatible providers, Ollama discovery and OPENROUTER\_API\_KEY.
  - [API Rate Limits](https://openrouter.ai/docs/api-reference/limits): \:free models at 20 a minute, 50 or 1,000 a day, and 402 on a negative balance.
  - [Rate Limits](https://console.groq.com/docs/rate-limits): RPM, RPD, TPM and TPD per model on the Free plan.
  - [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing): Which models have a free tier and how free-tier content is used.
  - [build.nvidia.com FAQ](https://build.nvidia.com/faq): Free prototyping, 40 requests a minute and no card.
  - [Workers AI pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/): 10,000 free Neurons a day and models that need a paid plan.
  - [API-Inference limits](https://modelscope.cn/docs/model-service/API-Inference/limits): Points per call, daily grants and the Aliyun account link.
  - [BigModel pricing](https://docs.bigmodel.cn/cn/guide/start/pricing): Free Flash models and which ones are paid.
  - [Ark free inference quota](https://www.volcengine.com/docs/ark/free-inference-quota): 500k tokens per model for new users and how to activate.
---
OpenCode 是开源的终端 AI 编程智能体，自带一批限时免费模型，也能用 /connect 接入任何一家模型平台。免费的路子大致三条：客户端内置的限免模型、各平台的免费 API 档、以及在自己电脑上跑的本地模型。

## 先说结论：先用内置限免，再接一家免费 API 兜底

- **最省事**：装好 OpenCode 后在 /models 里直接选带 Free 的模型，官方表 2026-12-08 共 13 款，全部限时免费、只能在 OpenCode 客户端里用。见「第四步」。
- **长期免费**：OpenRouter 的 :free 模型、NVIDIA NIM、Groq Free、Gemini API 免费档按次数或 token 限流但没有到期日；本地 Ollama 不限量，只看你的电脑。见「第二步」和「第三步」。
- **最大的坑**：限免模型随时下架，部分模型免费期会留存数据；别把公司代码或密钥交给免费档，关键任务留一家付费按量 API 作后备。见「第五步」。

## 第一步：先读懂限额口径，RPM、RPD 与 TPD

免费档几乎都按这几种口径限流，编程智能体一次任务会连发很多请求。

RPM 是每分钟请求数，RPD 是每天请求数，TPM / TPD 是每分钟 / 每天 token 数。编程智能体读文件、改代码、跑工具时会连续发请求，每天 50 次的额度可能一两个任务就用完；看免费档时先看 RPD 与 TPD，再看 RPM。

- **限时免费**：OpenCode 内置的 Free 模型、各家的新模型首发限免：不用注册别的平台，但随时可能转收费或下架。
- **长期免费档**：OpenRouter、NIM、Groq、Gemini、Cloudflare、智谱 Flash 等：没有到期日，靠 RPM / RPD / TPD 或每日额度限流，规则也会调整。
- **一次性额度**：火山方舟这类新用户赠送：用完即止，适合试跑，不适合长期当主力。
- **本地模型**：Ollama 在自己电脑上跑，不限次数，代价是显存、内存和模型大小。

## 第二步：海外平台的 7 条免费路子

按上手难度排；「大陆可用」一项只写官方写明的情况，标 — 的为官方未写明，汇总在「提醒与待核实」。

- **[OpenCode 内置免费模型](/d/opencode-zen-free-models/)**：免费内容：13 款限时免费模型；限制：只能在 OpenCode 客户端内用；Big Pickle 等 7 款免费期留存数据；大陆：—
- **[OpenRouter :free 模型](/d/openrouter-qwen4-max-free/)**：免费内容：模型名带 :free 即 $0；限制：20 次/分；买过不足 10 credits 每天 50 次，满 10 credits 每天 1,000 次；大陆：—
- **NVIDIA NIM**：免费内容：免费原型调用，OpenAI 兼容；限制：多数模型最高 40 次/分，免绑卡；大陆：—
- **Groq Free**：免费内容：gpt-oss-120b、gpt-oss-20b、qwen3.8-27b；限制：每款 30 次/分、1K 次/天、8K TPM、200K TPD；大陆：—
- **Gemini API 免费档**：免费内容：Gemini 4 Hydrogen、3.8 Flash 等 5 款；限制：4 Carbon/Neon/Argon 与 3.1 Pro Preview 不免费；免费档内容会用于改进 Google 产品；大陆：不支持（官方地区表不含中国大陆与香港）
- **Cloudflare Workers AI**：免费内容：每天 10,000 Neurons；限制：DeepSeek、GLM、Kimi 等模型要付费计划；大陆：—
- **Ollama 本地模型**：免费内容：本机运行不限次数；限制：取决于显存与内存；Ollama 云端模型收费；大陆：本地运行

## 第三步：国内平台 3 家免费额度

国内平台多数要手机号与实名；DeepSeek 不免费，列出来作按量付费的参照。

额度取自官方文档；实名与手机号要求以注册页为准。

- **魔搭 ModelScope**：免费内容：API-Inference 免费调用，OpenAI 兼容；限制：按魔粒计，每次 0.5/1/2；每日登录 200 魔粒，绑阿里云短期再加 50；大陆：可用；需绑阿里云账号并实名
- **智谱 BigModel**：免费内容：GLM-4.7-Flash（200K）等 4 款 Flash 免费；限制：另含 GLM-4-Flash-250414、GLM-4.6V-Flash、GLM-4.1V-Thinking-Flash；GLM-5.3-Flash 收费；大陆：可用
- **火山方舟**：免费内容：新用户每个模型 50 万 tokens；限制：一次性额度；要先开通模型服务；大陆：可用；需实名
- **DeepSeek API（付费参考）**：免费内容：deepseek-flash 输入（未命中缓存）$0.15–0.30/M，输出 $0.6–1.2/M；限制：不免费；错峰时段半价；大陆：可用；新用户赠额与实名要求未写明

## 第四步：在 OpenCode 里接入

1. 内置免费模型：打开 OpenCode，运行 /models，选名称带 Free 的模型即可。
2. 目录里已有的平台（OpenRouter、Groq、DeepSeek 等）：运行 /connect，选平台、填 API Key，再用 /models 选模型。OpenRouter 也可以把 OPENROUTER\_API\_KEY 设为环境变量。
3. OpenAI 兼容的平台（如 NVIDIA NIM 的 integrate.api.nvidia.com/v1、魔搭）：在 opencode.json 的 providers 里加一个自定义平台，package 用 openai-compatible，填 baseURL 与模型 ID。
4. 本地 Ollama：先 ollama serve 并 pull 一个模型，OpenCode 会自动探测 127.0.0.1:11434，模型直接出现在 /models，不用连接账号。
5. 不想看到内置免费模型：设置环境变量 OPENCODE\_DISABLE\_FREE\_MODELS=1。

## 第五步：按用途挑一种搭配

- **省事：只用内置免费模型**：不注册任何平台，/models 里换着用；某款下架或报额度用尽就换下一款。适合先试 OpenCode 好不好用。
- **混合：内置免费 + 一家免费 API + 本地**：日常用内置免费模型，再接 OpenRouter、Groq 或智谱 Flash 其中一家兜底；简单的改名、补注释交给本地 Ollama，省下在线额度。
- **看重质量：付费按量为主、免费为辅**：主力接 DeepSeek 这类按量付费 API，免费档只跑不重要的任务；账单可控、可用性有保障，也不用担心免费模型突然下架。

## 常见问题

- **OpenCode 内置的免费模型有哪几款？**：官方表 2026-12-08 列了 13 款，全部限时免费、只能在 OpenCode 客户端里用，在 /models 里选带 Free 的那几项就行。最新加入的 SubQ Savant 1.4 Free 有单独的每日请求上限，Tinsel Alpha Free 只在部分地区可用。模型随时下架，用前看一眼列表。
- **内置限免用完了怎么办？**：接一家长期免费的 API 兜底：OpenRouter 的 :free 模型、NVIDIA NIM、Groq 免费档按次数或 token 限流但没有到期日；不想联网就用本地 Ollama。
- **免费模型能把公司代码发过去吗？**：不建议。部分模型在免费期会留存数据，公司代码或密钥可能被用于训练；关键任务留一家付费按量 API 作后备，别把密钥交给免费档。

## 提醒与待核实

> [!WARNING]
> **按规则用，不要绕限制**：本站不提供绕过限流、批量注册或从第三方直连免费模型的方法，这类做法可能导致账号或 IP 被封。

- **限免会下架**：官方表里的免费模型全部标注限时，常见反馈是某款会在几周到几个月后停止免费。
- **数据留存**：Big Pickle、Tidepool Alpha、Seaglass Alpha、Iceman 与 Flint 40B 免费期会留存数据（Flint 40B 保留 30 天）；Tinsel Alpha 保留 30 天、SubQ Savant 1.4 留存请求供滥用审查，这两款不用于训练；别发公司代码、密钥和个人信息。
- **403 与 429**：常见反馈：部分网络或机房 IP 调用内置免费模型会返回 403，额度按 IP 计时会更快遇到 429；遇到就换一家 API 或本地模型。
- **上下文可能更短**：常见反馈：部分免费模型的上下文比付费版短，大仓库任务容易被截断。
- **待核实**：官方没有写明的几项：OpenCode 内置免费模型、OpenRouter、NVIDIA NIM、Groq、Cloudflare Workers AI 在中国大陆能否使用；内置免费模型是否需要登录 OpenCode 账号；DeepSeek 新用户赠额与实名要求；以及上面「上下文可能更短」一条。
- **OpenRouter 余额为负**：官方写明账户余额为负时，连 :free 模型也会返回 402。
- **Gemini 额度不能用 Cloud 赠金抵**：Google Cloud 的 $300 新用户赠金不能支付 Gemini API；超出免费档要单独付费。

- [Free Token Speed（token-speed-patrol）](https://john-walks-slow.github.io/token-speed-patrol/)：社区开发者用 GitHub Actions 定时测 OpenRouter、NIM、OpenCode 等免费模型的响应与成功率；非官方数据。

## 站内相关

- [2026 免费 AI API 额度盘点](/guides/free-ai-api-credits/)：9 家模型与搜索 API 的额度、绑卡与有效期。
- [Qwen4-Max / Hy4 Flash 免费端点](/d/openrouter-qwen4-max-free/)：100 万上下文，$0 API。
- [Flint 1.1 编程模型免费](/d/openrouter-flint-v1-1-free/)：262K 上下文，输入输出 $0。
- [TokenRouter 免费模型路由](/d/tokenrouter-free-model-route/)：DeepSeek V4.1 Flash 等免费模型，免绑卡。
- [WorkBuddy 国际版 DeepSeek V4.1 Flash 限免](/d/workbuddy-deepseek-v41-flash-free/)：12/1–12/14 限免两周，不扣积分。
- [WorkBuddy 混元 Hy4 Flash 限免](/d/workbuddy-hy4-flash-free-nov2026/)：11/16–11/30 的限免活动，已结束，留作参考。

## 来源与参考

- [Console Models](https://opencode.ai/docs/console/models/)：免费模型清单、限时说明、数据留存与 OPENCODE\_DISABLE\_FREE\_MODELS。
- [Providers](https://opencode.ai/docs/providers/)：/connect、/models、自定义 OpenAI 兼容平台、Ollama 自动发现与 OPENROUTER\_API\_KEY。
- [API Rate Limits](https://openrouter.ai/docs/api-reference/limits)：\:free 模型 20 次/分、每天 50 或 1,000 次与余额为负返回 402。
- [Rate Limits](https://console.groq.com/docs/rate-limits)：Free 计划各模型的 RPM、RPD、TPM 与 TPD。
- [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing)：哪些模型有免费档，以及免费档内容的使用方式。
- [build.nvidia.com FAQ](https://build.nvidia.com/faq)：免费原型调用、40 次/分与免绑卡。
- [Workers AI pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/)：每天 10,000 Neurons 免费与需付费计划的模型。
- [API-Inference 使用限制](https://modelscope.cn/docs/model-service/API-Inference/limits)：魔粒计费、每日发放与阿里云账号绑定要求。
- [BigModel 定价](https://docs.bigmodel.cn/cn/guide/start/pricing)：免费 Flash 模型清单与收费模型。
- [方舟免费推理额度](https://www.volcengine.com/docs/ark/free-inference-quota)：新用户每个模型 50 万 tokens 与开通要求。
