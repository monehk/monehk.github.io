---
title: "Cloudflare security-audit-skill 新版上手：PR 审查、$15–$100 成本账与「线索 vs 实锤」避坑"
url: cloudflare-security-audit-skill
description: "Cloudflare 重构开源代码审计 Skill：默认静态审查不执行代码，全仓审计官方估算约 $15–$100 模型花费，报告只是线索。安装条件、报价与解读一次讲清。"
category: software
date: 2026-12-11T11:20
verified: 2026-12-11
draft: false
deal: cloudflare-security-audit-skill
read_note: "官方博客发布页、GitHub 仓库 README 与 skills/security-audit/ 下的 UNIT-REVIEW.md、SKILL.md 于 2026-12-11 实读（HEAD b76cf16）；84,258 星为同日 GitHub API 读数；成本取自博客估算与 README 实测表，模型价格变动后实际花费会不同。"
title_en: "Cloudflare security-audit-skill (Dec 2026 Overhaul): Costs, PR Review & Caveats"
description_en: "Cloudflare's security-audit-skill runs no code by default, costs $15-$100 in model spend per audit and returns leads, not proof. How to set up and read it."
answer_en: "Cloudflare's security-audit-skill turns your coding agent into a repository auditor that runs none of your code by default and costs an estimated $15–$100 in model spend per full audit, with measured samples of $17–$51 and about a fifth of that for an incremental run. Treat the report as leads, not proof: one run found roughly half of what repeated runs find in total, so important code gets two runs. Checked 11 December 2026."
read_note_en: "The blog post, the repository README and skills/security-audit/UNIT-REVIEW.md and SKILL.md were read on 11 December 2026 at HEAD b76cf16; 84,258 stars is the GitHub API reading of the same day; costs come from the blog's estimate and the README's measured table and shift with model prices."
related_guides_en:
  - github-student-pack-rejected
body_en: |
  Cloudflare open-sourced security-audit-skill in June 2026 and it now carries 84,000-odd stars; on 9 December 2026 it shipped a rewrite ([Cloudflare blog](https://blog.cloudflare.com/new-security-audit-skill/) / [GitHub repository](https://github.com/cloudflare/security-audit-skill)) that makes the default path a layered review which runs no code, with the six-phase mode kept as a deep option. It audits your own application repository, not a third-party skill you downloaded; checking whether a skill is malicious is the job of tools such as [SkillSpector](https://github.com/NVIDIA/SkillSpector).

  ## The short answer: leads, not proof

  - **What it does**: turns your coding agent into a code auditor that reads the repository, finds defects and suggests fixes; the default audit runs none of your code. See Step 1.
  - **What it costs**: the official estimate is about $15-$100 in model spend per full audit, with measured samples of $17-$51; the incremental run costs about a fifth of a full one. See Step 2.
  - **How to read the report**: `confirmed`, `unclear` and `not checked` are the second check's verdicts, and `conditional` marks a finding that carries `Holds if: ...`; the default audit never produces `needs_validation`. See Step 3.
  - **Why one run is not enough**: Cloudflare measured a single run at roughly half of what repeated runs find in total, so important code gets two runs. See Step 4.

  ## Step 1: three things to have before installing

  Install by copying the repository's `skills/security-audit` into your agent's skills directory, or by handing the README to the agent and asking it to install; the documentation does not list a Cloudflare service signup as a prerequisite, and the scripts pull in nothing beyond Node and git.

  - **Runtime**: Node.js 18 or later and git; the scripts have no other dependencies.
  - **Coding agent**: one with sub-agents, namely OpenCode, Claude Code, Codex or Pi / oh-my-pi. Copy the skill into `~/.config/opencode/skills/`, `~/.claude/skills/`, `~/.codex/skills/` or `~/.omp/agent/skills/`; copy it with links resolved rather than symlinking, because a skill that changes mid-audit mixes two versions.
  - **Model**: no special security model is needed, just a frontier model you already pay for. Use the same model and reasoning effort for the driver and every agent; `medium` keeps the cost down and `high` goes deeper.
  - **Accounts**: the documentation lists no Cloudflare account, Workers subscription or API token as a prerequisite, only Node, git and a strong model.

  ## Step 2: choosing between the three cost tiers

  The rewrite made daily work cheap by default and left the expensive reproduction mode as an option. The blog frames day-to-day use as three tiers, and the README's measured numbers are the ones to budget with.

  - **Diff review**: one read-only reviewer per merge request, reading only the change; it reports defects the change introduces and never blocks a merge on its own. Output is a comment, SARIF or a Code Quality report.
  - **Incremental audit**: the unit review run with `--baseline` and `--stale-only`, so it re-reads only units whose files changed and carries the other findings over. On Cloudflare's runs that was about 13% of the units and 16-20% of the tokens of a full audit, which the blog rounds to about a fifth of the cost.
  - **Full audit**: every unit, then an independent second check, then the cross-unit pass and whichever later passes `advise.cjs` lists. This is the default before a release or after a large feature.
  - **Six-phase audit**: the retained deep mode, documented at 120-150 agents and 6-9 hours, for reproducing findings when the code can actually run; the blog tells anyone who used the old workflow to ask for a "six-phase audit".

  Budget from the measured table rather than the headline range: a 47-unit service took about $17 and 1-1.7 h, a 65-unit one about $20 and 2 h, a 56-unit one heavy in session and token code about $31 and 2.6 h, and a 183-unit framework 225 agents and about $51 in 2.5 h, all at effort `medium`. The blog's own benchmark ran $190 across 10 repositories, about $19 each.

  ## Step 3: reading the verdicts in the report

  Every finding is one model's claim from reading source, checked by a second model that did not find it; the report tells you which of those checks happened, and that distinction is what separates a lead from proof.

  - **confirmed**: the second check reproduced the path and the impact is bounded; this is the set worth scheduling a fix for.
  - **unclear**: the second check could not settle it, so the report marks it and you treat it as a lead.
  - **conditional**: the finding depends on one fact outside the repository and carries `Holds if: ...`; its severity is the one it has when that fact favours an attacker.
  - **not checked**: a finding the second check never reached; the final report lists these separately so you can see the gap.
  - **needs_validation**: the six-phase verdict for a lead with an exact unresolved fact and no severity, where a lead stays when no sandbox was available; the default audit does not use this word.
  - **Refuted and not security**: findings the second check disproved or found to have no security effect, listed with the reason so you can check the checker.

  ## Step 4: why one pass is not enough

  A clean first pass is a baseline, not a clean bill of health. The README is unusually direct about both the coverage gap and the noise, and the tool prints its own price before it starts.

  - **One run finds about half**: the README's design principles say that in their test runs a single run found roughly half of the vulnerabilities that repeated runs found in total.
  - **How to close the gap**: for important code run the audit twice and merge with `final-report.cjs --also`, or add a second unit pass on the third of units ranked by `advise.cjs --second-pass`, which is cheaper than a second full audit.
  - **Noise is concentrated in the middle**: in Cloudflare's measurements most high findings were real and about half of the medium and low ones were noise or overstated, so triage by severity instead of trusting the count.
  - **See the estimate first**: `advise.cjs --repo <dir>` prints the steps, the agents, the time and the cost for that repository, which is the number to approve before an audit runs.

  ## FAQ

  - **Do I need a Cloudflare account or a paid plan?**: The documentation does not list a Cloudflare account or paid plan as a prerequisite. It asks for Node.js 18 or later, git and an agent with sub-agents, plus a model you already have; the repository is MIT-licensed and the scripts have no dependencies.
  - **What does one full audit cost and how long does it take?**: The blog estimates about $15-$100 in model spend for a typical service; the README's measured medium repositories came in at $17-$51 and 1-2.5 hours at effort `medium`, and small ones at 20-40 minutes.
  - **Is this a replacement for a penetration test?**: Not on its own. The default audit executes no code, so anything that depends on deployment settings, runtime state or another service stays a lead that you confirm in staging.
  - **How is it different from SkillSpector?**: SkillSpector, NVIDIA's scanner, inspects an agent skill for poisoning and prompt injection before you install it; security-audit-skill audits your application code for defects, so the two look at different layers.
  - **Which agents does it support?**: OpenCode, Claude Code, Codex and Pi / oh-my-pi, each with its own skills directory; Codex needs a driver started with `--sandbox danger-full-access`.

  ## Caveats and open questions

  - **The report is a list of unfixed defects**: keep it and the baseline out of public repositories, because they name holes that nobody has patched yet.
  - **Six-phase is not the budget option**: the README says it cost several times a full audit and found fewer of the known defects, and without execution most of its results stay `needs_validation`; the 120-150 agents and 6-9 hours are the current README's and SKILL.md's figures, not what the pre-rewrite README said.
  - **The sandbox requirement is real**: six-phase reproduction needs an OS-enforced sandbox with networking off, an allowlisted environment and resource limits; without it the workflow refuses to execute and keeps leads as `needs_validation`.
  - **Two setup traps**: the Codex row of the README's harness table asks for a driver with `--sandbox danger-full-access`, and for Pi / oh-my-pi the README suggests the native OMP reviewers in `DELEGATION.md` instead of starting reviewers with the OpenCode harness.
  - **Numbers move**: the star count, model prices and the measured cost table all change, so re-read the README before quoting a budget to a team.

  ## Sources

  - [Cloudflare blog: Open-sourcing the new security-audit skill](https://blog.cloudflare.com/new-security-audit-skill/): the 9 December 2026 release, the $15-$100 estimate, the $190 across 10 repositories benchmark, the three-tier daily use and the six-phase pointer for users of the old workflow.
  - [Repository README](https://github.com/cloudflare/security-audit-skill/blob/main/README.md): the install table and skills directories, the measured cost table, the six-phase row at 120-150 agents and 6-9 h, the one-run coverage note, `advise.cjs --repo` and the output file list.
  - [UNIT-REVIEW.md](https://github.com/cloudflare/security-audit-skill/blob/main/skills/security-audit/UNIT-REVIEW.md): the default audit steps, the second check's verdicts of confirmed, unclear or not checked, and the conditional marker.
  - [SKILL.md](https://github.com/cloudflare/security-audit-skill/blob/main/skills/security-audit/SKILL.md): the six-phase row and the incremental run of the unit review with `--baseline` and `--stale-only`.
  - [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector): the skill scanner this article only uses to draw the boundary.
---

Cloudflare 在 2026 年 6 月开源的 `security-audit-skill` 现在有 8.4 万颗星，12 月 9 日官方发布重构版（[Cloudflare 博客](https://blog.cloudflare.com/new-security-audit-skill/) / [GitHub 仓库](https://github.com/cloudflare/security-audit-skill)）：默认流程改成不执行代码的分层审查，六阶段模式保留为深度选项。它审的是你自己的业务代码仓库，不是下载来的第三方 Skill——检查一个 Skill 有没有投毒，是 [SkillSpector](https://github.com/NVIDIA/SkillSpector) 这类工具的活。

## 先说结论：线索不是实锤

- **它做什么**：把你的编码智能体变成代码审计员，读仓库、找漏洞、给修复建议；默认审计不执行你的代码。见第一步。
- **花多少钱**：官方口径约 $15–$100 模型花费（一次全仓），README 实测样本 $17–$51；增量跑法约为全仓的 1/5。见第二步。
- **报告怎么读**：`confirmed`、`unclear`、`not checked` 是二次复核的判定，`conditional` 是加在发现上的标记（`Holds if: …`）；默认审计不会产出 `needs_validation`。见第三步。
- **为什么跑一遍不够**：官方实测单次约等于多轮重复运行总漏洞的一半，重要代码要跑两次。见第四步。

## 第一步：装之前备齐三样东西

安装方式是把仓库里的 `skills/security-audit` 拷进编码智能体的技能目录，或者直接把 README 交给智能体让它装；官方文档没有把 Cloudflare 服务注册列为安装前置条件，脚本除了 Node 与 git 不拉别的东西。

- **运行环境**：Node.js 18 或更高，加上 git；脚本没有其它依赖。
- **编码智能体**：要支持子智能体（sub-agents）的智能体，官方点名 OpenCode、Claude Code、Codex、Pi / oh-my-pi。技能目录分别是 `~/.config/opencode/skills/`、`~/.claude/skills/`、`~/.codex/skills/`、`~/.omp/agent/skills/`；要拷贝过去而不是软链，审计中途换了版本会串成两个版本。
- **模型**：不需要专门的安全模型，用你手上的前沿模型即可。官方建议 driver 和每个智能体用同款模型、同推理强度；`medium` 省钱，`high` 更深。
- **账号**：文档里没有把 Cloudflare 账号、Workers 订阅或 API token 列为前置条件，安装只看 Node、git 和一个强模型。

## 第二步：三档成本怎么选

重构版把日常使用变便宜了，把贵的复现模式留成可选项。博客按三档讲日常用法，真正做预算时看 README 的实测表。

- **Diff review**：每个合并请求一个只读审查员，只读这次改动；只报这次改动引入的问题，也不会因此卡住合并。输出是评论、SARIF 或 Code Quality 报告。
- **Incremental audit**：用 `--baseline` 和 `--stale-only` 跑全仓审计（unit review），只重读有文件变动的单元，其余发现沿用上次结果。按 Cloudflare 的实测量，约读了 13% 的单元、用了全仓 16–20% 的 token，博客把成本说成约全仓的 1/5。
- **Full audit**：全仓每个单元审一遍，再做独立二次复核，然后跑跨单元串联和 `advise.cjs` 列出的后续步骤。发版前、大功能合并后跑这一档。
- **Six-phase audit**：保留的深度模式，官方标注 120–150 agents、6–9 小时，用于代码能跑起来时复现漏洞；博客对用惯旧流程的人说，直接要一个「six-phase audit」即可。

预算按实测表算，别按标题区间算：47 个单元的服务约 $17、1–1.7 小时，65 个单元约 $20、2 小时，56 个单元但会话与 token 代码多约 $31、2.6 小时，183 个单元的框架用了 225 agents、约 $51、2.5 小时，全部是 effort `medium`。博客自己的基准是 10 个仓库共 $190，约 $19 一个。

## 第三步：报告里的判定怎么读

每条发现都是一个模型读源码得出的主张，再由另一个没有参与发现的模型复核；报告会写清这次复核到哪一步，这个区别就是线索与实锤的分界。

- **confirmed**：二次复核复现了路径、影响有界，这一类值得排期去修。
- **unclear**：二次复核没能定论，报告会标出来，只能当线索用。
- **conditional**：结论取决于仓库外的一个事实，报告会写 `Holds if: ...`；严重度按「该事实对攻击者有利」时算。
- **not checked**：二次复核没覆盖到的发现，最终报告会单列，让你看见缺口。
- **needs_validation**：六阶段审计的判定，表示「有一个明确未定的事实、暂时不给严重度」；缺沙盒时线索就停在这里，默认全仓审计不会用这个词。
- **Refuted and not security**：被二次复核推翻、或判定没有安全影响的条目，逐条附理由，方便你反过来检查检查者。

## 第四步：为什么跑一遍不够

第一次全绿只是基线，不是体检通过。README 对覆盖率缺口和噪音都很直白，工具也会在开跑前先报自己的价。

- **单次约等于一半**：README 的设计原则写，在他们自己的测试里，跑一遍大约只能找出多轮重复运行总漏洞数的一半。
- **怎么补**：重要代码跑两遍，用 `final-report.cjs --also` 合并；或者用 `advise.cjs --second-pass` 排出第一遍最没读透的三分之一单元，加一轮第二遍审查，比再跑一次全仓便宜。
- **噪音集中在中低危**：按 Cloudflare 的实测，高危发现大多是真的，中低危约一半是噪音或夸大，所以按严重度分诊，别只数条数。
- **先看报价**：`advise.cjs --repo <dir>` 会打印这个仓库要跑哪些步骤、多少智能体、多久、多少钱，开跑前要批准的就是这个数。

## 常见问题

- **需要 Cloudflare 账号或付费订阅吗？**：官方文档没有把 Cloudflare 账号或付费订阅列为前置条件。安装只要 Node.js 18 或更高、git、一个支持子智能体的编码智能体，以及你已有的模型；仓库是 MIT 许可，脚本零依赖。
- **一次全仓审计多少钱、多久？**：博客估一个典型服务约 $15–$100 模型花费；README 实测的中型仓库是 $17–$51、effort `medium` 下 1–2.5 小时，小仓库 20–40 分钟。
- **它能替代渗透测试吗？**：不能单独替代。默认审计不执行代码，任何依赖部署配置、运行时状态或另一个服务的结论，都只是线索，要在测试环境自己验证。
- **它和 SkillSpector 有什么区别？**：NVIDIA 的 SkillSpector 是装之前扫描 Agent Skill 有没有投毒、提示注入的风险；security-audit-skill 审的是你的应用代码本身，两层不同。
- **支持哪些智能体？**：OpenCode、Claude Code、Codex、Pi / oh-my-pi，各有自己的技能目录；Codex 要用带 `--sandbox danger-full-access` 的 driver 起。

## 提醒与待核实

- **报告是一张未修漏洞清单**：报告和 baseline 都别提交进公开仓库，里面写了还没人补的洞。
- **六阶段不是省钱选项**：README 说它花掉数次全仓审计的钱、找到的已知漏洞还更少，不执行代码时多数结果停在 `needs_validation`；120–150 agents 与 6–9 小时是现版 README 和 SKILL.md 的标注，不是重构前 README 的说法。
- **沙盒要求是真的**：六阶段复现要 OS 级强制的沙盒，关外网、只留白名单环境、限资源；缺这些，流程会拒绝执行、把线索留在 `needs_validation`。
- **两个安装坑**：README 的 harness 表里 Codex 要 `--sandbox danger-full-access` 的 driver；Pi / oh-my-pi 那行建议改用 `DELEGATION.md` 里的原生 OMP reviewer，而不是用 OpenCode harness 起审查员。
- **数字会动**：星数、模型价格和实测成本表都会变，向团队报预算前重读一遍 README。

## 来源与参考

- [Cloudflare 博客：Open-sourcing the new security-audit skill](https://blog.cloudflare.com/new-security-audit-skill/)：2026 年 12 月 9 日发布、$15–$100 估算、10 个仓库 $190 的基准、日常三档用法，以及对旧流程用户「要 six-phase audit」的说明。
- [仓库 README](https://github.com/cloudflare/security-audit-skill/blob/main/README.md)：安装表与技能目录、实测成本表、六阶段 120–150 agents/6–9 小时那一行、单次覆盖率说明、`advise.cjs --repo` 与输出文件清单。
- [UNIT-REVIEW.md](https://github.com/cloudflare/security-audit-skill/blob/main/skills/security-audit/UNIT-REVIEW.md)：默认全仓审计步骤、二次复核的 confirmed / unclear / not checked、conditional 标记。
- [SKILL.md](https://github.com/cloudflare/security-audit-skill/blob/main/skills/security-audit/SKILL.md)：六阶段那一行，以及用 `--baseline` 和 `--stale-only` 跑增量审计。
- [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector)：本文只用来划清边界的 Skill 扫描工具。
