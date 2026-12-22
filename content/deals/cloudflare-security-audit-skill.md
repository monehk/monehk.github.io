---
title: '[全球]Cloudflare security-audit-skill：开源代码审计 Skill，全仓审计约 $15–$100 模型花费'
url: cloudflare-security-audit-skill
category: software
link: https://github.com/cloudflare/security-audit-skill
domain: github.com
brand: security-audit-skill
value: 免费（MIT 开源，模型花费自付）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Cloudflare 官方开源代码审计 Skill（8.4 万星）：PR 审查、增量与全仓三档，默认不执行代码，全仓约 $15–$100 模型花费
regions: '[全球] 装进 OpenCode、Claude Code、Codex 或 Pi / oh-my-pi，在本地或 CI 审自己的仓库；模型按实际消耗付费'
kyc_level: none
identity_requirement: none
residency_requirement: none
phone_requirement: none
funding_requirement: none
platform_requirement:
- desktop
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 需要 Node.js 18+、git 和一个支持子智能体的编码 Agent（OpenCode / Claude Code / Codex / Pi oh-my-pi）；自备前沿模型，审计按模型消耗计费——官方估算全仓约 $15–$100，README 实测 $17–$51；默认审计不执行目标代码，依赖部署配置或运行时状态的结论要在测试环境自己复核；报告列的是未修漏洞，别提交进公开仓库。
steps:
- git clone https://github.com/cloudflare/security-audit-skill，把 skills/security-audit 拷进所用 Agent 的技能目录（要拷贝、不要软链）
- 在仓库里对 Agent 说 security audit this codebase，或先跑 node advise.cjs --repo <目录> 看步骤、智能体数与费用估算
- 日常在 PR 上用 diff review；有 baseline 后用 --baseline --stale-only 跑增量；发版前跑全仓
- 重要代码再跑一遍，用 final-report.cjs --also 合并两次结果；报告与 baseline 留在私有环境
risk: '按模型消耗付费：官方估 $15–$100、README 实测 $17–$51，跑六阶段要花数次全仓的钱；报告只是高可信线索，依赖线上配置或跨服务鉴权的问题要自己验；别把报告提交进公开仓库。'
source: GitHub cloudflare/security-audit-skill（2026-12-11 实读：84,258 Stars、2026-06-18 建仓、HEAD b76cf16、MIT 许可、最近提交 2026-12-09；README 与 skills/security-audit/UNIT-REVIEW.md、SKILL.md 实读；官方博客 2026-12-09 发布重构版）
last_verified: '2026-12-11'
verified: true
draft: false
title_en: '[Global]Cloudflare security-audit-skill: an open-source code auditor for your own repo'
value_en: Free (MIT; model spend separate)
highlight_en: 'Cloudflare''s open-source code-audit skill (84,000+ stars): diff review, incremental and full audits, no code executed by default, about $15-$100 in model spend per audit'
regions_en: '[Global] Copy it into OpenCode, Claude Code, Codex or Pi / oh-my-pi and audit your own repository locally or in CI; you bring the model and pay for what it uses'
conditions_en: 'Requires Node.js 18 or later, git and a coding agent with sub-agents (OpenCode, Claude Code, Codex or Pi / oh-my-pi). You bring a frontier model and the audit is billed by model spend, with the official estimate at about $15-$100 for a full audit and the README''s measured runs at $17-$51. The default audit executes none of your code, so anything that depends on deployment settings or runtime state must be confirmed in staging. The report lists unfixed defects, so keep it out of public repositories.'
steps_en:
- git clone https://github.com/cloudflare/security-audit-skill, then copy skills/security-audit into the skills directory of your agent (copy it, do not symlink)
- In the repository, tell the agent security audit this codebase, or run node advise.cjs --repo <dir> first to see the steps, agent count and cost estimate
- Use diff review on pull requests, --baseline with --stale-only for the incremental audit, and a full audit before a release
- Run important code a second time and merge with final-report.cjs --also; keep the report and baseline private
risk_en: 'You pay for model usage: the official estimate is $15–$100 and the README''s own run cost $17–$51, while six phases cost several full-repo audits; the report is a high-confidence lead only, so anything depending on live config needs your own check; never commit it to a public repo.'
source_en: GitHub cloudflare/security-audit-skill read on 11 December 2026 (84,258 stars, created 18 June 2026, HEAD b76cf16, MIT licence, latest commit 9 December 2026; README, skills/security-audit/UNIT-REVIEW.md and SKILL.md read; official blog post of 9 December 2026 announcing the rewrite)
body_en: 'security-audit-skill is Cloudflare''s coding-agent skill for auditing your own application code. It splits a repository into units of about 12 files, has one agent review each, runs an independent second check on every finding, then a cross-unit pass, and writes FINAL-REPORT.md plus findings.json, SARIF and a baseline. The 9 December rewrite made the default path static, so it reads source without executing it, and moved the sandboxed reproduction into an optional six-phase mode. For day-to-day work it offers one read-only reviewer per pull request, an incremental run that re-reads only the units whose files changed for about a fifth of the cost, and a full audit before a release. It runs wherever your agent runs, needs only Node.js 18 or later, git and a frontier model, and the documentation lists no Cloudflare account as a prerequisite. The report is a set of strong leads rather than proof, and Cloudflare''s own measurements say one run finds roughly half of what repeated runs find in total, so high-stakes code gets two runs.'
---

security-audit-skill 是 Cloudflare 给编码智能体写的代码审计 Skill：把仓库切成约 12 个文件一个单元，每个单元一个智能体审，每条发现再过一遍独立二次复核，然后跑跨单元串联，最后产出 FINAL-REPORT.md、findings.json、SARIF 和 baseline。12 月 9 日的重构把默认流程做成静态审查——只读源码、不执行目标代码，把需要沙盒的复现挪进可选的六阶段模式。日常用法是 PR 上一个只读审查员、有 baseline 后跑只要变动单元的增量审计（约全仓 1/5 成本）、发版前跑全仓；它跟着你的智能体跑在本地或 CI，只要 Node.js 18+、git 和一个前沿模型，官方文档没有把 Cloudflare 账号列为前置条件。报告是一组高可信线索而不是实锤，Cloudflare 自己的实测也说单次运行只相当于多轮总漏洞的一半，核心代码建议跑两遍。
