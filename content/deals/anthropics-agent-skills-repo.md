---
title: '[全球]Anthropic官方Agent Skills仓库：20万Star技能样例，多数Apache-2.0'
url: anthropics-agent-skills-repo
category: software
link: https://github.com/anthropics/skills
domain: github.com
brand: Anthropic
value: 免费（多数 Apache-2.0）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Claude 官方 203k Stars 技能仓库：创意设计、开发测试、企业通信、文档四类技能，含 docx／pdf／pptx／xlsx 生产级技能，多数 Apache-2.0，Claude Code 一条命令装
regions: '[全球] 在线取用；Claude Code、Claude.ai 与 API 三端可用'
kyc_level: none
identity_requirement: none
residency_requirement: none
phone_requirement: none
funding_requirement: none
platform_requirement:
- desktop
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 需要 Claude Code、Claude.ai 或 API 账号；仓库内技能逐个授权（多数 Apache-2.0，少数仅演示）；官方声明仅供演示与学习，生产使用前要自行测试。
steps:
- 打开 github.com/anthropics/skills，读 README 并从 skills/ 目录挑需要的技能
- Claude Code 里运行 /plugin marketplace add anthropics/skills 注册市场
- 再运行 /plugin install document-skills@anthropic-agent-skills 或 example-skills@anthropic-agent-skills
- 也可直接 clone，把某个技能文件夹复制进 ~/.claude/skills/
risk: 仓库无统一 LICENSE，技能逐个授权，商用前要看清每个文件夹的许可；官方标注「仅供演示与教育」，行为可能与 Claude 内置实现不同；插件市场与技能格式仍在演进，旧技能可能失效。
source: Anthropic GitHub 官方仓库
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] Anthropic Agent Skills repo: 200k-star skill examples, mostly Apache-2.0'
value_en: Free (Apache-2.0)
highlight_en: 'Claude official repo with 203k stars: creative, development, enterprise and document skills, including production docx/pdf/pptx/xlsx skills, mostly Apache-2.0, installable in Claude Code with one command.'
regions_en: '[Global] Available online; works with Claude Code, Claude.ai and the API'
conditions_en: Needs a Claude Code, Claude.ai or API account; each skill carries its own license (mostly Apache-2.0, a few demo-only); Anthropic says the skills are for demonstration and education, so test before production use.
risk_en: There is no single LICENSE for the repo; skills are licensed individually, so check each folder before commercial use. Anthropic marks them as demonstration and educational material, and behaviour may differ from Claude built-ins. The plugin marketplace and skill format are still evolving, so older skills can break.
body_en: Launched in September 2025 and still updated on 1 Dec 2026, with 203,582 stars and 23,831 forks. The repo is split into skills/ (creative and design, development and technical, enterprise and communication, documents), spec/ (the Agent Skills specification) and template/. Every skill is a self-contained folder with a SKILL.md plus scripts and resources. The docx, pdf, pptx and xlsx skills are the production implementations behind Claude document capabilities and, like most skills here, are open source under Apache-2.0. In Claude Code, run /plugin marketplace add anthropics/skills to register the marketplace, then install document-skills or example-skills.
steps_en:
- Open github.com/anthropics/skills, read the README and pick skills from the skills/ folder
- In Claude Code run /plugin marketplace add anthropics/skills to register the marketplace
- Then run /plugin install document-skills@anthropic-agent-skills or example-skills@anthropic-agent-skills
- Or clone the repo and copy a skill folder into ~/.claude/skills/
source_en: Anthropic official GitHub repository
---
2025-09 上线，2026-12-01 仍在更新，203,582 Stars、23,831 forks。仓库分 skills/（创意与设计、开发与技术、企业与通信、文档）、spec/（Agent Skills 规范）与 template/。每个技能是独立文件夹，含 SKILL.md 与脚本资源；docx、pdf、pptx、xlsx 四套是 Claude 文档能力的生产实现，和多数技能一样以 Apache-2.0 开源。Claude Code 里用 /plugin marketplace add anthropics/skills 注册市场，再安装 document-skills 或 example-skills。
