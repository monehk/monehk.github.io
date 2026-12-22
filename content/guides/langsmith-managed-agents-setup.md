---
title: "LangSmith Managed Agents 上手指南：Studio 与 mda CLI 部署、成本拆解 (2026)"
url: langsmith-managed-agents-setup
description: "LangSmith Managed Agents（Beta）怎么上手：Studio 零代码配置、mda CLI 部署，加 Plus 首月免 1 席与模型费三笔真实成本。"
category: ai
date: 2026-12-10T20:10
verified: 2026-12-10
draft: false
lang: both
deal: langsmith-managed-agents-plus-free-seat
related_guides:
  - free-ai-api-credits
  - claude-code-usage-limits
read_note: "LangChain 发布博客、Managed Agents 产品页与 FAQ、定价页（Plus 卡横幅）、LangSmith Cloud changelog 的促销原文、文档的 CLI 参考、部署页、渠道页、per-user heartbeat 页、BYOC 与自托管页，2026-12-10 逐页读取；没走注册与账单流程的部分标待核实。"
title_en: "LangSmith Managed Agents: Setup & Real Costs"
description_en: "LangSmith Managed Agents is in beta and Plus-only. Here is the Studio and mda CLI setup, plus the real cost of seats, model calls and LSU usage."
answer_en: "Managed Agents is in beta and open only on LangSmith Plus and every Enterprise plan — the free Developer plan has no Agent Server. Model calls are yours to pay by default (bring your own key), platform usage is metered in LSU at $1 per LSU, and the free-seat offer for December 2026 upgrades is worded differently in the changelog, the pricing page and the launch post, so trust your own invoice. Checked 10 December 2026."
read_note_en: "LangChain's launch post, the Managed Agents product page and FAQ, the pricing page (Plus card banner), the promo wording in the LangSmith Cloud changelog, and the docs for the CLI, deploy, channels, per-user heartbeat, BYOC and self-hosting, all read on 10 December 2026; anything not walked through end to end is marked unverified."
body_en: |
  LangChain launched LangSmith Managed Agents on 9 December 2026. It runs the Deep Agents harness on LangSmith Agent Server with memory, channels, sandboxes, schedules and tracing already wired, and it is in beta. Managed Agents is only open on Plus and Enterprise, and Plus upgrades made between 7 and 31 December include one free seat for the first month. This guide goes in the order that saves money: whether you qualify, the two ways to start, the three layers that bill, and how to keep the bill down. Every number below is from an official page.

  ## The short answer: who can use it, what is free, what still bills

  - **Who can use it**: Managed Agents is open on Plus and on every Enterprise plan. The free Developer plan has no Agent Server. See Step 1.
  - **What is free**: the changelog says Plus upgrades from 7 to 31 December 2026 include one free seat for the first month, and the invoice then bills the full seat count prorated from that date; the pricing page and the launch post say something different, "free for new users till end of year". Read both, and trust your own invoice. See Step 4.
  - **What still bills**: model calls are yours to pay by default (bring your own key), or you can route them through LLM Gateway. Platform usage is metered in LSU at $1 per LSU. See Step 4.

  ## Step 1: check that you are on Plus or Enterprise

  The product page states it plainly: it is available on the Plus plan and on all Enterprise plans. Here is what each plan covers.

  - **Developer**: $0 per seat per month, up to 5,000 base traces a month, one seat, and no Agent Server, so a hosted agent cannot run.
  - **Plus**: $39 per seat per month, up to 10,000 base traces a month, unlimited seats, and one Small Agent Server included on serverless hosting at no charge.
  - **Enterprise**: custom pricing, and the only plan that can run BYOC or self-hosting.

  ### Why the free Developer plan cannot run it

  Agent Server is the runtime Managed Agents sits on; the product FAQ says Managed Agents builds a complete offering on top of Agent Server. On the pricing page's feature table the Agent Server row gives Developer nothing, while Plus includes one Small serverless Agent Server. So Plus is the cheapest way in, not a free tier.

  ## Step 2: start in Studio with plain language

  Studio needs no code. You describe the agent you want in plain language, and LangSmith Chat drafts its configuration, including instructions, model, connections and channels. You review each step and save to deploy, and every run is traced.

  ### Three steps to a running agent

  1. Sign in at smith.langchain.com and describe the agent in Studio: what it should do, which tools or connections it needs, and where people will talk to it.
  2. Review the draft Chat produces: the instructions, the model, the connections and the channels. Change any of them in the same panel.
  3. Save to deploy, then test it in LangSmith, in Slack, or through a Gmail or Outlook inbox.

  ### Channels: Slack, Teams, email and webhooks

  - **Slack**: mentions, direct messages and thread replies all start runs.
  - **Teams and webhooks**: the product page lists Slack, Teams, or any webhook-driven app; the docs cover Slack and a custom HTTP channel for anything that can post a JSON webhook.
  - **Email**: the launch post says you can test in LangSmith, Slack, or by email through a Gmail or Outlook inbox.

  ### Export from Studio to code

  A Studio agent can be exported as a Python or TypeScript project, which starts from the existing configuration, so you can add custom tools, middleware and channels. The CLI reference points to a separate page on export limitations, so read it before you rely on an export.

  ## Step 3: deploy with the mda CLI

  Use this path when you need custom tools, middleware or channels that only exist in code. The CLI ships inside the `managed-deepagents` Python package.

  ### Install and scaffold

  - **Scaffold**: run `uvx --from managed-deepagents mda init my-agent`. The command declares `managed-deepagents` as a project dependency.
  - **Install**: `cd my-agent` then `uv sync`, and check the install with `uv run mda --version`.
  - **What you get**: `agent.py`, `instructions.md`, `pyproject.toml`, `.env` and `.gitignore`. The PyPI package always writes a Python project.

  ### Fill in .env

  - **LANGSMITH_API_KEY**: authenticates the deploy. On an interactive terminal `mda deploy` also offers to paste a key or sign in through the browser.
  - **Model key**: such as `OPENAI_API_KEY`. If the configured model needs a key and none is in `.env`, the shell or the workspace secrets, the deploy fails before upload.
  - **What travels**: non-reserved `.env` entries, such as model keys, MCP tokens and custom tool credentials, are forwarded as hosted deployment secrets. Platform variables such as `LANGSMITH_API_KEY` and `LANGGRAPH_HOST_API_KEY` are not uploaded.

  ### Deploy

  Run `uv run mda deploy`. It compiles the project, syncs `instructions.md` and `skills/` to Context Hub, uploads the source and triggers a hosted build.

  - **Default**: a Serverless Agent Server, which scales to zero when idle.
  - **Always on**: `uv run mda deploy --agent-server-type dedicated` for a Dedicated Agent Server.
  - **Without waiting**: `--no-wait` triggers the build and returns without polling, which also skips schedule reconciliation for that deploy.
  - **Region**: `LANGSMITH_ENDPOINT` picks the region and defaults to GCP US; APAC is `https://apac.api.smith.langchain.com`. Set it before the first deploy, because browser sign-in follows it too.

  ### Files in the project are the features

  The launch post puts it simply: a file in the schedules folder provisions a recurring run on deploy, a file in the channels folder connects the agent to Slack or a webhook, and a memory file turns on durable memory.

  - **Schedules**: a file in `schedules/` becomes a cron job when the deployment goes live.
  - **Heartbeat**: the docs call it a per-user heartbeat, and it is not built in. You add `middleware/heartbeat.py`, which creates one hourly cron for each person who messages the agent in a Slack DM.
  - **Channels**: `uv run mda channels init slack` writes a Slack declaration into `channels/`.
  - **Memory**: memory is scoped to the user and to the agent, and dreaming reviews recent traces to update it.

  ### Versions, BYOC and self-hosting

  - **BYOC**: use Managed Agents CLI and SDK v0.10 or later, and point `LANGSMITH_ENDPOINT` at the data plane's API URL.
  - **Self-hosted**: needs LangSmith v0.18 or later and CLI and SDK v0.11 or later, and rejects Serverless deployments.
  - **Licence**: BYOC is only available for customers on the Enterprise plan, and self-hosted LangSmith is an add-on to the Enterprise plan.

  ## Step 4: the three real cost layers

  A $39 seat is the smallest part of the bill. Here is what else can land on a card.

  ### 1) Plus seats: $39 per seat per month

  - **What a seat is**: a distinct user in the organization, and invited users count. Seats bill monthly on the 1st or prorated if added mid-month, with no credit for removed seats. The free month covers one seat only, and LSU usage, including traces over 10,000, is billed during the free month as well.
  - **The first-month promo, in both official versions**: the changelog says upgrades from 7 to 31 December 2026 include one free seat for the first month, with the invoice billing one seat fewer until the free month ends and then the full seat count prorated from that date; the Plus card on the pricing page carries a blue banner reading "Free for new users till end of year", and the launch post says free access to LangSmith Plus for all new subscribers through the end of the year.

  ### 2) Model calls: bring your own key by default

  - **Default**: you supply the provider key. OpenAI, Anthropic, Google, Azure and any compatible provider work, and different subagents can use different models.
  - **The other route**: LLM Gateway adds automatic provider fallbacks, spend limits and Zero Data Retention from one endpoint, and the pricing page lists buying model access with Gateway Credits.
  - **The multiplier**: an hourly heartbeat is 24 model runs a day per person, about 720 a month, and the docs say quiet ticks still run.

  ### 3) Platform usage: metered in LSU

  - **The unit**: 1 LSU is $1, and every metered product converts its own rates into LSU. Base traces 14 days are the cheap tier; extended traces 180 days cost more.
  - **Agent Server**: Plus includes one Small serverless server; further capacity bills at 0.0675 LSU per vCPU-hour for runtime compute, 0.0090 per GiB-hour for runtime memory, 0.177 per vCPU-hour for database compute and 0.025 per GiB-hour for database memory.
  - **Sandboxes**: Plus includes 8 LSU of sandbox usage a month, then compute at 0.0576 LSU per vCPU-hour, memory at 0.01845 per GiB-hour and storage at 0.000123 per GiB-hour, all billed per second. The 10-sandbox limit sits on the Developer side; the Plus cell states no cap.

  ### 4) BYOC and self-hosting: Enterprise only

  These are not something Plus can switch on. BYOC is generally available on AWS and in beta on GCP and Azure, and both routes need a sales conversation first.

  ## Step 5: keep the bill from surprising you

  - **The end date**: put the day the free month ends in your calendar. The changelog says the invoice bills the full seat count prorated from that date.
  - **A spend limit**: set a workspace spend limit in LangSmith billing before the agent does real work.
  - **Fewer heartbeats**: the docs suggest a lower cron frequency, or creating the heartbeat only after someone opts in, because every tick is a model call.
  - **Evals are set up separately**: `mda init` creates none. Run `uv run mda evals init -i` from the project root when you want Harbor tasks, and let the coding agent write them.
  - **Keep .env local**: the scaffold's `.gitignore` already ignores `.env`, `.env.*` and `.mda/`.

  ## FAQ

  - **Can a free Developer account run Managed Agents?**: No. It is open on Plus and Enterprise only, and Developer has no Agent Server.
  - **Is Plus completely free until the end of the year?**: The official wording differs. The changelog gives one free seat for the first month and a prorated invoice afterwards; the pricing page and launch post say free for new users through the end of the year. Which one reaches your invoice is unverified, so check the billing page.
  - **Does $39 include model costs?**: No. Model calls are yours by default; only LLM Gateway Credits change who bills them.
  - **Is the heartbeat a built-in check?**: No. You write the middleware, and it creates an hourly cron per Slack DM user; each tick is a model run.
  - **Can it run in my own cloud?**: Yes, with BYOC or self-hosted LangSmith, and both are Enterprise only.

  ## Caveats and open questions

  - **The sign-up flow**: LangSmith's deploy docs list "add a payment card" in the Studio template flow, so a card being needed is a fair reading, but it is not confirmed on the upgrade page.
  - **Which promo applies**: whether the first-month seat or the end-of-year wording reaches an actual invoice is unverified; the billing page decides.
  - **Mainland China**: no regional limit is stated, and sign-up and payment run through LangSmith Cloud with Google or GitHub login and monthly self-serve billing. Whether an account can be opened and paid for from the mainland is unconfirmed, so this guide does not claim it works there.
  - **Beta**: every docs page says Managed Agents is in beta, so features and prices can change.

  ## Sources

  - [Introducing LangSmith Managed Agents](https://www.langchain.com/blog/langsmith-managed-agents): the 9 December 2026 launch post, with Studio, export, schedules and the end-of-year wording.
  - [LangSmith Managed Agents](https://www.langchain.com/langsmith/managed-agents): the Plus and Enterprise limit, channels, sandboxes and dreaming.
  - [LangSmith pricing](https://www.langchain.com/pricing): the three plans, 1 LSU = $1, Agent Server and sandbox rates, and the Plus banner.
  - [LangSmith Cloud changelog](https://docs.langchain.com/langsmith/changelog): the first-month free seat wording.
  - [Managed Agents CLI reference](https://docs.langchain.com/langsmith/python/managed-agents-cli): init, evals init -i and the version requirements.
  - [Deploy a Managed Agent](https://docs.langchain.com/langsmith/python/managed-agents-deploy): deploy, regions and secrets routing.
  - [Run a per-user heartbeat](https://docs.langchain.com/langsmith/python/managed-agents-heartbeats): the hourly cron and the 24 runs a day.
  - [Connect Managed Agents to channels](https://docs.langchain.com/langsmith/python/managed-agents-channels): the channels folder, Slack and custom HTTP.
  - [BYOC](https://docs.langchain.com/langsmith/byoc) and [self-hosted](https://docs.langchain.com/langsmith/self-hosted): both Enterprise only.

  ## Related

  - [2026 free AI API credits: nine providers with no card or an ID check](/en/guides/free-ai-api-credits/)
  - [Claude Code usage limits: the 5-hour and weekly windows](/en/guides/claude-code-usage-limits/)
  - [LangSmith Managed Agents: one free Plus seat for the first month](/en/d/langsmith-managed-agents-plus-free-seat/)
---

LangChain 在 2026 年 12 月 9 日发布 LangSmith Managed Agents（Beta）：把 Deep Agents 这套 agent 框架跑在 LangSmith 自己的 Agent Server 上，记忆、渠道、沙箱、定时与追踪都已经接好。它只在 Plus 与 Enterprise 开放，而 12 月 7 日到 31 日之间新升级的 Plus 含首月 1 个免费席。这篇按「先看够不够格 → 两条上手路径 → 三笔成本 → 防账单」的顺序走，每个数字都注明出自哪一页官方页面。

## 先说结论：能不能用、免费在哪、还要付什么

- **能不能用**：Managed Agents 只对 Plus 和所有 Enterprise 方案开放，免费 Developer 档没有 Agent Server。见第一步。
- **免费在哪**：changelog 写 12 月 7 日至 31 日新升级 Plus「首月免 1 席」，免费月结束后按实际席位数从那天起按比例出账；定价页和发布博客另写「新用户免费到年底」。两套说法并列，不要合成一句，以你自己的账单为准。见第四步。
- **还要付什么**：模型调用默认自己出（BYOK），也可以走 LLM Gateway；平台用量按 LSU 计费，1 LSU = $1。见第四步。

## 第一步：先确认你有资格（Plus 或 Enterprise）

产品页原话：它只在 Plus 方案和所有 Enterprise 方案上提供。三档分别是什么，定价页写得很清楚。

- **Developer**：$0/席/月，每月最多 5,000 条 base traces，1 个席位，没有 Agent Server——托管的 agent 跑不起来。
- **Plus**：$39/席/月，每月最多 10,000 条 base traces，席位不限，含 1 个 Small Agent Server（serverless 托管上免费）。
- **Enterprise**：定制价，也是唯一能用 BYOC 与自托管的方案。

### 免费档为什么不行

Agent Server 是 Managed Agents 的运行时，产品页的 FAQ 写 Managed Agents 是在 Agent Server 之上搭出来的一整套。定价页的功能表里，Agent Server 一行在 Developer 栏不给额度，Plus 栏写明含 1 个 Small serverless Agent Server。所以最低门槛是 Plus，不是免费档。

## 第二步：在 Studio 里用自然语言起一个

Studio 不写代码。你在里面用平常的话描述想要的 agent，LangSmith Chat 起草配置——instructions、模型、连接、渠道——你逐项确认，保存即部署，每次运行都有 trace。

### 三步起一个 agent

1. 登录 smith.langchain.com，在 Studio 里描述这个 agent 要做什么、要接哪些工具或连接、人会在哪里跟它说话。
2. 逐项检查 Chat 起草的配置：instructions、模型、连接、渠道。哪一项不对，就在同一个面板里改。
3. 保存部署，然后在 LangSmith、Slack，或通过 Gmail/Outlook 邮箱试跑。

### 渠道：Slack、Teams、邮箱与 webhook

- **Slack**：被 @、私聊、线程回复都能起一次运行。
- **Teams 与 webhook**：产品页写的是「Slack、Teams，或任何 webhook 驱动的应用」；文档的渠道页目前给出 Slack 和自定义 HTTP 两种声明，任何能发 JSON webhook 的服务都能接。
- **邮箱**：发布博客写可以在 LangSmith、Slack，或通过 Gmail 或 Outlook 收件箱试跑。

### 从 Studio 导出到代码

Studio 里做好的 agent 能导出成 Python 或 TypeScript 项目，导出的项目以现有配置为起点，之后再加自定义工具、middleware 和渠道。CLI 参考页把导出的限制放在单独一页，真要依赖导出，先读那一页。

## 第三步：用 mda CLI 部署

要自定义工具、middleware 或只有代码里才有的渠道，就走这条路。CLI 随 `managed-deepagents` 这个 Python 包发布。

### 装好并建项目

- **建项目**：运行 `uvx --from managed-deepagents mda init my-agent`。这条命令会把 `managed-deepagents` 写进项目依赖。
- **装依赖**：`cd my-agent` 之后 `uv sync`，用 `uv run mda --version` 确认装好。
- **生成的文件**：`agent.py`、`instructions.md`、`pyproject.toml`、`.env`、`.gitignore`。PyPI 上的包写的永远是 Python 项目。

### 填 .env

- **LANGSMITH_API_KEY**：给这次部署做认证。在交互终端里，`mda deploy` 也会提示你粘贴 key 或走浏览器登录。
- **模型商的 key**：例如 `OPENAI_API_KEY`。模型需要 key，而 `.env`、shell 和工作区 secret 里都没有，部署会在上传前就失败。
- **会上传什么**：非保留的 `.env` 条目（模型 key、MCP token、自定义工具凭据）会作为托管部署的 secret 转发；`LANGSMITH_API_KEY`、`LANGGRAPH_HOST_API_KEY` 这类平台变量不会上传。

### 部署

运行 `uv run mda deploy`。它编译项目、把 `instructions.md` 和 `skills/` 同步到 Context Hub、上传源码，再触发托管部署构建。

- **默认**：Serverless Agent Server，空闲时缩到零。
- **常开**：要 Dedicated Agent Server 就加 `--agent-server-type dedicated`。
- **不等构建**：`--no-wait` 触发后直接退出，这一次部署也就跳过 schedule 的核对。
- **区域**：`LANGSMITH_ENDPOINT` 决定部署到哪个区域，默认 GCP US；亚太是 `https://apac.api.smith.langchain.com`。第一次部署前就设好，浏览器登录也跟着它走。

### 目录里的文件就是功能

发布博客的原话：`schedules` 目录放一个文件，部署时就会有一条定时运行；`channels` 目录放一个文件，就接上 Slack 或 webhook；放一个 memory 文件，持久记忆就打开。

- **定时**：`schedules/` 里的文件在部署上线后变成 cron 作业。
- **心跳**：文档叫 per-user heartbeat，不是内置开关。要自己写 `middleware/heartbeat.py`，给每个在 Slack 私聊过它的人建一条小时级 cron。
- **渠道**：`uv run mda channels init slack` 会在 `channels/` 里写一份 Slack 声明。
- **记忆**：记忆按用户和按 agent 分开，dreaming 会回看最近的 trace 来更新记忆。

### 版本、BYOC 与自托管

- **BYOC**：Managed Agents CLI 与 SDK 要 v0.10 或更新，`LANGSMITH_ENDPOINT` 填数据面的 API 地址。
- **自托管**：要 LangSmith v0.18 或更新，CLI 与 SDK 要 v0.11 或更新，而且不接受 Serverless 部署。
- **授权**：BYOC 只对 Enterprise 客户开放；自托管 LangSmith 是 Enterprise 方案的附加项。

## 第四步：三笔真实成本

$39 的席位是账单里最小的一块。真正会出账的是下面三层。

### ① Plus 席位：$39/席/月

- **席是什么**：组织里的一个用户，受邀未接受的也算。席位每月 1 日出账，月中加席按比例，删席不退。免费月只免 1 个席，LSU 用量（含超出 1 万条的 trace）在免费月里也照常计费。
- **首月促销，官方两套说法**：changelog 写 12 月 7 日至 31 日新升级含首月 1 个免费席，免费月结束前账单少算一个席，结束后按实际席位数从那天起按比例出账；定价页 Plus 卡挂着蓝条「Free for new users till end of year」，发布博客写新订阅者免费到年底。

### ② 模型调用：默认自己出 key

- **默认**：模型商的 key 自己出。OpenAI、Anthropic、Google、Azure 和兼容 provider 都行，不同子 agent 可以用不同模型。
- **另一条路**：走 LLM Gateway，可以在一个端点配自动 fallback、花费上限和 Zero Data Retention；定价页也列了用 Gateway Credits 按量买模型调用。
- **会放大的一处**：每小时一次的心跳，每人每天 24 次模型调用、每月约 720 次，文档写明安静时也照跑。

### ③ 平台用量：按 LSU 计费

- **单位**：1 LSU = $1，每个计费项按自己的费率折算成 LSU。base trace 保留 14 天，是便宜的那一档；extended trace 保留 180 天，更贵。
- **Agent Server**：Plus 含 1 个 Small serverless；再加容量按资源算——运行时 0.0675 LSU/vCPU-小时、运行时内存 0.0090 LSU/GiB-小时、数据库 0.177 LSU/vCPU-小时、数据库内存 0.025 LSU/GiB-小时。
- **Sandboxes**：Plus 含每月 8 LSU 的 sandbox 用量，之后计算 0.0576 LSU/vCPU-小时、内存 0.01845 LSU/GiB-小时、存储 0.000123 LSU/GiB-小时，全部按秒计；「最多 10 个」那句写在 Developer 栏，Plus 栏没写上限。

### ④ BYOC 与自托管：Enterprise 授权

这两样不是 Plus 能自己打开的开关。BYOC 在 AWS 已正式可用，在 GCP 与 Azure 还是 beta；两条路都要先跟销售谈。

## 第五步：防意外账单

- **记下结束日**：免费月结束那天写进日历。changelog 写明之后按实际席位数从该日起按比例出账。
- **设花费上限**：在 LangSmith 的账单页设一个 workspace 花费上限，再让 agent 干真活。
- **心跳降频**：文档自己建议降低 cron 频率，或者等人主动要了再建，因为每次 tick 都是一次模型调用。
- **evals 单独初始化**：`mda init` 不建 evals，要用就在项目根目录运行 `uv run mda evals init -i`，会起 Harbor 工作区并交给编码 agent 写任务。
- **.env 留在本地**：脚手架生成的 `.gitignore` 已经忽略 `.env`、`.env.*` 和 `.mda/`。

## 常见问题

- **免费 Developer 账号能跑 Managed Agents 吗？**：不能。它只对 Plus 和 Enterprise 开放，Developer 没有 Agent Server。
- **12 月底前升级 Plus 完全免费吗？**：官方说法不一致。changelog 是首月免 1 席、之后按比例出账；定价页和博客是新用户免费到年底。哪一套落到你的账单上未核实，去账单页看。
- **$39 包含模型费吗？**：不包含。模型调用默认自己付，只有 LLM Gateway Credits 会改变由谁出账。
- **心跳是内置巡检吗？**：不是。要自己写 middleware，它给每个 Slack 私聊用户建一条小时级 cron，每次 tick 都是一次模型调用。
- **能在自己的云里跑吗？**：能，走 BYOC 或自托管 LangSmith，但两者都只对 Enterprise 开放。

## 提醒与待核实

- **注册流程**：部署文档的模板流程里列了「add a payment card」，所以「开通要卡」是合理读法，但没在升级页上确认。
- **哪套促销生效**：「首月免 1 席」和「免费到年底」在实际账单上哪个生效未核实，以账单页为准。
- **大陆可用**：官方没写地区限制，注册与付款走 LangSmith 云端，用 Google 或 GitHub 登录、自助月付。能否在大陆完成开通与付款没有确认，所以本文不标大陆可用。
- **Beta**：文档每页都写 Managed Agents 在 beta，功能与价格都可能变。

## 来源与参考

- [Introducing LangSmith Managed Agents](https://www.langchain.com/blog/langsmith-managed-agents)：2026 年 12 月 9 日的发布博客，Studio、导出、定时与「免费到年底」的原话。
- [LangSmith Managed Agents 产品页](https://www.langchain.com/langsmith/managed-agents)：Plus/Enterprise 门槛、渠道、沙箱与 dreaming。
- [LangSmith 定价页](https://www.langchain.com/pricing)：三档价格、1 LSU = $1、Agent Server 与 Sandbox 费率、Plus 卡蓝条。
- [LangSmith Cloud changelog](https://docs.langchain.com/langsmith/changelog)：首月免 1 席的原文。
- [Managed Agents CLI reference](https://docs.langchain.com/langsmith/python/managed-agents-cli)：init、evals init -i 与版本要求。
- [Deploy a Managed Agent](https://docs.langchain.com/langsmith/python/managed-agents-deploy)：部署、区域与 secret 转发。
- [Run a per-user heartbeat](https://docs.langchain.com/langsmith/python/managed-agents-heartbeats)：小时级 cron 与每人每天 24 次运行。
- [Connect Managed Agents to channels](https://docs.langchain.com/langsmith/python/managed-agents-channels)：channels 目录、Slack 与自定义 HTTP。
- [BYOC](https://docs.langchain.com/langsmith/byoc) 与 [自托管](https://docs.langchain.com/langsmith/self-hosted)：两者都只对 Enterprise 开放。

## 站内相关

- [2026 免费 AI API 额度：9 家免卡与实名门槛](/guides/free-ai-api-credits/)
- [Claude Code 用量限制：5 小时与每周](/guides/claude-code-usage-limits/)
- [LangSmith Managed Agents：新升级 Plus 首月免 1 席](/d/langsmith-managed-agents-plus-free-seat/)
