---
title: '[全球]vercel-labs/skills：一条命令给AI装技能，支持80+编码智能体（MIT）'
url: vercel-labs-skills-cli
category: software
link: https://github.com/vercel-labs/skills
domain: github.com
brand: Vercel Skills
value: 免费（MIT 开源）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Vercel Labs 的开源技能 CLI：npx skills add 一条命令把任意 Agent Skill 装进 Claude Code、Codex、Cursor 等 80+ 个智能体，41,958 Stars
regions: '[全球] 本机 Node 环境；支持 80+ 编码智能体'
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
conditions: 需 Node.js 22.20+；技能来自第三方仓库，装之前要自己看清来源与许可；只负责安装与同步，不提供模型额度。
steps:
- 在项目目录运行 npx skills add vercel-labs/agent-skills
- 按提示勾选要装的技能与目标编码智能体
- 用 npx skills list 查看已装技能，npx skills check 查更新
- 想全项目可用就加 -g 装到全局
risk: 技能来自第三方，等于让智能体执行外部指令与脚本，装前要审来源；npx 拉包要注意供应链风险；Node 版本低于 22.20 会失败；技能本身不带模型额度。
source: GitHub vercel-labs/skills
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] vercel-labs/skills: install agent skills with one command for 80+ coding agents (MIT)'
value_en: Free (MIT)
highlight_en: 'Vercel Labs open-source skill CLI: npx skills add installs any agent skill into Claude Code, Codex, Cursor and 80+ more agents, 41,958 stars.'
regions_en: '[Global] Local Node environment; supports 80+ coding agents'
conditions_en: Needs Node.js 22.20 or later; skills come from third-party repos, so check the source and license before installing; it only installs and syncs skills and provides no model quota.
risk_en: Skills are third-party instructions and scripts your agent will execute, so review the source before installing. Pulling packages through npx carries supply-chain risk. Node below 22.20 fails. Skills include no model quota.
body_en: '41,958 stars under the MIT license, still updated on 2 Dec 2026. It is the installer for the open Agent Skills ecosystem: pick a skill from skills.sh or a GitHub repo, run npx skills add <repo>, then choose the skills and target agents. Skills install into the current project by default; add -g for global. Other commands search (find), list, check for updates, update and restore from the lock file. Skills are plain SKILL.md folders and can be committed with the project. It supports OpenCode, Claude Code, Codex, Cursor and 80+ agents.'
steps_en:
- In your project, run npx skills add vercel-labs/agent-skills
- Pick the skills and the coding agents you want
- Run npx skills list to see installed skills and npx skills check for updates
- Add -g to install globally across projects
source_en: GitHub vercel-labs/skills
---
41,958 Stars、MIT 协议，2026-12-02 仍在更新。它是开放 Agent Skills 生态的安装器：从 skills.sh 或 GitHub 仓库挑技能，npx skills add <仓库> 后按提示选技能与目标智能体，默认装进当前项目，加 -g 装到全局。另有 find 搜索、list 列出、check 查更新、update 升级、install 按 lock 恢复；技能以 SKILL.md 形式落地，可随项目提交。支持 OpenCode、Claude Code、Codex、Cursor 等 80+ 个智能体。
