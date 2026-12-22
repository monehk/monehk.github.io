---
title: "Claude Code 用量限制：5 小时与每周"
url: claude-code-usage-limits
description: "Claude Code 与聊天共用一份额度，Pro/Max 有 5 小时与每周两层限额：5 小时从首条消息起算，每周固定时间重置；用 /usage 看剩余。"
category: ai
date: 2026-12-07
verified: 2026-12-07
draft: false
read_note: "Claude 帮助中心、claude.com 定价页与 Claude Code 官方文档，2026-12-07 读取；未写明的标待核实。"
title_en: "Claude Code Usage Limits: 5-Hour and Weekly"
description_en: "Claude Code shares one allowance with Claude chat; Pro and Max have 5-hour and weekly limits. The 5-hour window starts at your first message."
answer_en: "Claude Code uses the same allowance as Claude on the web, desktop and mobile, under two limits: a 5-hour window that starts with your first message and resets in full five hours later, and a weekly limit that resets at a fixed day and time assigned to your account. Verified Ultra accounts have no 5-hour limit, and Settings > Usage on claude.ai (or /usage in Claude Code) shows where you stand and when the next reset is. Checked 7 December 2026."
read_note_en: "Claude Help Center, the claude.com pricing page and the Claude Code docs, read 7 Dec 2026; anything not stated there is marked unverified."
body_en: |
  Hitting a usage limit halfway through a Claude Code task is the most common interruption for subscribers. Three facts help: Claude Code and Claude chat draw on the same allowance; Pro and Max have both a 5-hour and a weekly limit; and the weekly limit resets at a fixed time assigned to your account, not on a rolling basis from when you started. The details below come from Anthropic's own pages.

  ## The short answer: one allowance, two limits

  - **Shared**: Usage in Claude on the web, desktop and mobile and in Claude Code, IDE extensions included, counts against the same limits.
  - **Two limits**: The 5-hour limit starts with your first message and resets in full five hours later (see Step 2); the weekly limit resets at a fixed day and time assigned to your account (see Step 3). Verified Ultra accounts have no 5-hour limit.
  - **Where to check**: Settings > Usage on claude.ai shows the current session and the next reset; in Claude Code, use /usage. The four options at the limit are in Step 4.

  ## Step 1: know which plan you are on

  Prices are US web prices from claude.com; in-app prices can differ. Anthropic gives multiples of Pro rather than fixed message counts.

  - **Free ($0)**: Limited usage every five hours and every week; the Free plan on the pricing page doesn't include Claude Code.
  - **Pro ($20 a month, or $17 a month billed yearly)**: The annual plan is $200 billed up front. It has a 5-hour limit and a weekly limit across all models; Fable is paid with usage credits.
  - **Max ($100 a month)**: Five times Pro every five hours and every week, monthly billing only. There's a separate weekly Fable limit (the pricing page says Fable can use up to half your weekly limit).
  - **Ultra ($200 a month)**: Ten times Pro every week, monthly billing only; Max 20x is now called Ultra. Verified accounts have no 5-hour limit, and a temporary limit applies until verification; there's also a separate weekly Fable limit.

  > [!NOTE]
  > **Is your Ultra account verified?**: Anthropic verifies accounts automatically using factors like account and payment history. Open Settings > Usage: if there's no Current session bar, you're verified. Verifying a phone number at checkout is separate and doesn't lift the temporary limit.

  ## Step 2: how the 5-hour limit works

  - **When it starts**: The period starts when you send your first message and resets in full five hours later. If you run out sooner, you wait until it resets.
  - **What uses it up**: Anthropic lists conversation length and complexity, the features you use, the model and the effort level; longer attachments and longer conversations mean fewer messages.
  - **Switching models doesn't help**: The Claude Code docs say the session and weekly windows are shared across all models, so /model won't restore access after a limit.

  ## Step 3: the weekly limit resets at a fixed time

  The weekly limit covers all models and resets once a week at a fixed time assigned to your account. The day and time don't change with when you start using Claude or when your subscription began, and you get the full allowance each cycle. Settings > Usage shows the next reset.

  > [!WARNING]
  > **Chat spends the same allowance**: Long chats and tasks on the web reduce what's left for Claude Code that week. Anthropic also reserves the right to adjust limits for capacity, including extra weekly or monthly caps.

  ## Step 4: what happens at the limit, and your options

  - **Wrap-up allowance**: If you hit the 5-hour limit mid-response, Claude Code may show "Usage limit reached · wrapping up" and finish the step in progress. The allowance is small, capped and counts toward your weekly limit. On Pro it applies up to once per weekly period; on Max it can apply each time you hit a 5-hour limit. It's rolling out gradually.
  - **Turn on usage credits**: Pro, Max and Ultra can turn on usage credits to keep working past the limit at extra cost; /usage-credits in Claude Code opens Settings > Usage on claude.ai.
  - **Use the Console API**: Another option Anthropic lists is switching to a Claude Console account and buying API credits at standard API rates. The monthly API credits that come with Max and Ultra can't be used in Claude Code or the Claude apps.
  - **Upgrade or wait**: If you hit limits often, consider upgrading (Pro to Max, Max to Ultra), or wait for the reset.

  > [!WARNING]
  > **Check ANTHROPIC\_API\_KEY**: If the ANTHROPIC\_API\_KEY environment variable is set, Claude Code authenticates with that key and you're billed for API usage instead of using your subscription. To stay within the plan, decline the API credit option and check what's left with /status.

  ## Step 5: ways to save usage, from the official docs

  The Claude Code docs say token use grows with context size; each of these comes from the official docs.

  - **Use /clear between tasks**: Start fresh with /clear when you switch to unrelated work, since stale context costs tokens on every later message. Use /rename first so you can come back with /resume.
  - **/compact with instructions**: Add what to keep after /compact, such as code samples and API usage, or put compaction instructions in your project's CLAUDE.md.
  - **Find the big users with /usage**: On a subscription, /usage shows how much skills, subagents, plugins and MCP servers account for, with suggested changes.
  - **Pick the model for the task**: The docs suggest Sonnet for most coding and Opus for complex architecture or multi-step reasoning; switch with /model.
  - **Block files with deny rules**: Claude Code has no official .claudeignore. The documented way is a Read rule under permissions.deny in settings.json, such as Read(./.env). It's a permission control first; the docs don't say how much usage it saves (unverified).

  ## FAQ

  - **Does Claude Code share limits with the web app?**: Yes. Web, desktop, mobile and Claude Code, including IDE plugins, all draw on the same allowance, so heavy web use leaves less for coding.
  - **When does the 5-hour limit reset?**: It starts at your first message and the full allowance returns five hours later, with the next message starting a new window. Verified Ultra accounts do not have the 5-hour layer.
  - **Where do I see the remaining allowance?**: Settings > Usage on claude.ai shows what this window has used and when it resets, and /usage inside Claude Code shows the same. At the limit you either wait or switch to pay-as-you-go API billing.

  ## Caveats and open questions

  - **Exact message counts**: Anthropic doesn't publish message counts or hours per plan, only multiples; specific numbers you see elsewhere aren't official.
  - **Limits can change**: Anthropic says it may adjust limits for capacity and doesn't guarantee uninterrupted service; prices and plans can change too.
  - **Team and Enterprise**: This page covers individual Pro, Max and Ultra plans; Team and Enterprise have their own help article.

  ## Related on this site

  The monthly API credits on Max and Ultra can't be used in Claude Code but can go to a Console organization; see the entry. For free models beyond your plan, see the free AI API and OpenCode guides.

  - [Claude Max/Ultra monthly API credits](/en/d/claude-max-monthly-api-credits/): Amounts by plan and linking a Console organization.
  - [9 APIs, with or without a card](/en/guides/free-ai-api-credits/): Allowances, card checks and expiry →
  - [Built-in, free APIs or local models](/en/guides/opencode-free-models/): Free allowances and rate limits →

  ## Sources

  - [Use Claude Code with your Pro, Max, or Ultra plan](https://support.claude.com/en/articles/11145838): Shared limits, the wrap-up allowance, options at the limit and ANTHROPIC\_API\_KEY.
  - [How do usage and length limits work?](https://support.claude.com/en/articles/11647753): When the 5-hour limit starts, the fixed weekly reset and what affects usage.
  - [What is the Pro plan?](https://support.claude.com/en/articles/8325606): Pro pricing, annual billing and limits.
  - [What is the Max plan?](https://support.claude.com/en/articles/11049741): Max's 5x usage, weekly Fable limit and monthly billing.
  - [What is the Ultra plan?](https://support.claude.com/en/articles/17728952): Ultra's 10x weekly usage, verified accounts and temporary limits.
  - [Plans & pricing](https://claude.com/pricing): Prices, the $200 annual plan and what Free includes.
  - [Manage costs effectively](https://code.claude.com/docs/en/costs): /usage, /clear, /compact, /model and usage credits.
  - [Settings files and precedence](https://code.claude.com/docs/en/settings): Where settings.json lives and a permissions.deny Read example.
---
用 Claude Code 改到一半弹出用量上限，是订阅用户最常遇到的打断。弄清三件事就不容易被打个措手不及：Claude Code 和 Claude 聊天共用一份额度；Pro 和 Max 同时有 5 小时与每周两层限额；每周限额在账号固定的时间点重置，不是从你开始用的那一刻往后滚动。下面按 Anthropic 官方页面逐条说明。

## 先说结论：一份额度，两层限额

- **共用**：Claude 网页、桌面、手机端和 Claude Code（含 IDE 插件）的用量都算进同一套限额。
- **两层**：5 小时限额从你发出第一条消息起算、5 小时后整额恢复（见「第二步」）；每周限额在账号固定的日期和时间重置（见「第三步」）。Ultra 验证账号没有 5 小时限额。
- **在哪看**：claude.ai 的 Settings > Usage 显示本轮已用和下次重置时间；Claude Code 里可以用 /usage。撞到上限后的四个选项见「第四步」。

## 第一步：先认清你用的是哪一档

价格为 claude.com 定价页的美元网页订阅价，手机应用内价格可能不同；Anthropic 不公布固定条数，只给相对 Pro 的倍数。

- **Free（$0）**：每 5 小时和每周都有限额；定价页的 Free 档不含 Claude Code。
- **Pro（$20/月，年付折合 $17/月）**：年付一次付 $200。有 5 小时限额和覆盖所有模型的每周限额；Fable 要用 usage credits 付费。
- **Max（$100/月）**：每 5 小时和每周都是 Pro 的 5 倍，只能按月付。另有单独的 Fable 每周限额（定价页写明 Fable 最多占每周限额的一半）。
- **Ultra（$200/月）**：每周是 Pro 的 10 倍，只能按月付；原 Max 20x 已改名 Ultra。验证过的账号没有 5 小时限额，未验证前适用临时限额；同样有单独的 Fable 每周限额。

> [!NOTE]
> **Ultra 是否已验证**：Anthropic 按账号和付款记录等自动验证，无需手动操作；打开 Settings > Usage，看不到 Current session 进度条就说明已验证。结账时验证手机号是另一回事，不会解除临时限额。

## 第二步：5 小时限额怎么起算

- **起点**：从你发出第一条消息开始计时，5 小时后整额恢复；中途用完，就等到恢复时间再用。
- **什么影响消耗**：官方列出的因素有：对话长度和复杂度、用到的功能、所选模型和 effort 档位；附件越长、当前对话越长，能发的消息越少。
- **换模型无效**：Claude Code 文档写明，订阅的会话和每周额度跨所有模型共用，撞限额后用 /model 换模型恢复不了。

## 第三步：每周限额在固定时间重置

每周限额覆盖所有模型，在分配给你账号的固定时间每周重置一次。重置的星期几和时间不随你何时开始使用、何时开始订阅而变化，每个周期都给满额。下次重置时间在 Settings > Usage 里看。

> [!WARNING]
> **聊天也在花同一份**：在网页端跑长对话、长任务，同样会减少这一周留给 Claude Code 的余量。Anthropic 也保留按容量调整限额、另设每周或每月上限的权利。

## 第四步：撞到限额时会发生什么、能怎么办

- **收尾额度**：回答写到一半撞上 5 小时限额时，Claude Code 可能显示「Usage limit reached · wrapping up」，把当前这一步做完；这部分很小、有上限，并计入每周限额。Pro 每个每周周期最多一次，Max 每次撞 5 小时限额都可能触发。该功能逐步推出。
- **开 usage credits**：Pro、Max、Ultra 都可以开启 usage credits，在限额之后继续用，按量另计费；在 Claude Code 里运行 /usage-credits 会打开 claude.ai 的 Settings > Usage。
- **改用 Console API**：官方列出的另一种做法是切到 Claude Console 账号购买 API 额度，按标准 API 费率计费。注意 Max 和 Ultra 附送的每月 API 额度不能用在 Claude Code 或 Claude 应用里。
- **升级或等待**：经常撞限额可以考虑升级（Pro 到 Max、Max 到 Ultra），或者等限额重置。

> [!WARNING]
> **检查 ANTHROPIC\_API\_KEY**：系统里设了 ANTHROPIC\_API\_KEY 环境变量时，Claude Code 会用这个 Key 认证，产生 API 费用，而不是用订阅额度。想留在订阅额度内，遇到 API 额度选项时拒绝，并用 /status 查看剩余额度。

## 第五步：按官方文档省用量

Claude Code 文档说，token 消耗随上下文大小增加；以下做法都出自官方文档。

- **换任务就 /clear**：切到不相关的工作时用 /clear 重新开始，旧上下文会在之后每条消息里白白消耗 token；想回头找，先 /rename 再清，之后用 /resume。
- **/compact 带上指示**：/compact 后面写明要保留什么，例如只保留代码示例和 API 用法；也可以在项目 CLAUDE.md 里写压缩说明。
- **用 /usage 找大头**：订阅用户在 /usage 里能看到技能、子智能体、插件、MCP 服务器各占多少，以及逐条建议。
- **按任务选模型**：文档建议大多数编码任务用 Sonnet，复杂架构和多步推理再用 Opus，用 /model 随时切换。
- **不让它读的文件用 deny 规则**：Claude Code 没有官方的 .claudeignore；官方方式是在 settings.json 的 permissions.deny 里写 Read 规则，例如 Read(./.env)。这首先是权限控制，能否明显省用量官方没写（待核实）。

## 常见问题

- **Claude Code 和网页版共用额度吗？**：共用。网页、桌面、手机端和 Claude Code（含 IDE 插件）的用量都算进同一套限额，在网页用掉的多，代码里就少。
- **5 小时限额什么时候恢复？**：从你发出第一条消息起算，5 小时后整额恢复，之后再用会开新的一轮；Ultra 验证账号没有 5 小时这一层。
- **在哪看还剩多少？**：claude.ai 的 Settings > Usage 显示本轮已用和下次重置时间，Claude Code 里输入 /usage 看同一份数据；撞到上限时只能等重置或换 API 按量付费。

## 提醒与待核实

- **具体条数**：Anthropic 不公布每档能发多少条或能跑多久，只给倍数；网上的具体数字都不是官方口径。
- **限额会调整**：官方写明可能按容量调整限额、不保证不中断服务，价格和方案也可能变化，以官方页面为准。
- **团队与企业版**：本文只讲个人 Pro、Max、Ultra；Team 和 Enterprise 的规则见官方另一篇帮助文章。

## 站内相关

Max、Ultra 每月附送的 API 额度不能用在 Claude Code 里，但可以绑 Console 组织另作他用，详见条目页。想在额度之外找免费模型，看站内的免费 AI API 与 OpenCode 两篇。

- [Claude Max/Ultra 每月送 API 额度](/d/claude-max-monthly-api-credits/)：各档金额与绑定 Console 组织的方法。
- [9 家模型与搜索 API：免卡 5 家、需卡或实名 4 家](/guides/free-ai-api-credits/)：逐家写清额度、绑卡与有效期 →
- [内置限免、免费 API 与本地模型怎么选](/guides/opencode-free-models/)：各平台免费额度与速率限制 →

## 来源与参考

- [Use Claude Code with your Pro, Max, or Ultra plan](https://support.claude.com/en/articles/11145838)：限额共享、收尾额度、撞限额后的选项与 ANTHROPIC\_API\_KEY。
- [How do usage and length limits work?](https://support.claude.com/en/articles/11647753)：5 小时限额的起算、每周固定时间重置与影响消耗的因素。
- [What is the Pro plan?](https://support.claude.com/en/articles/8325606)：Pro 的价格、年付与限额。
- [What is the Max plan?](https://support.claude.com/en/articles/11049741)：Max 的 5 倍用量、Fable 每周限额与仅月付。
- [What is the Ultra plan?](https://support.claude.com/en/articles/17728952)：Ultra 的 10 倍每周用量、验证账号与临时限额。
- [Plans & pricing](https://claude.com/pricing)：各档价格、年付 $200 与 Free 档包含的功能。
- [Manage costs effectively](https://code.claude.com/docs/en/costs)：/usage、/clear、/compact、/model 与 usage credits。
- [Settings files and precedence](https://code.claude.com/docs/en/settings)：settings.json 位置与 permissions.deny 的 Read 规则示例。
