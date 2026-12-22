---
title: '[全球]Impeccable：给编码智能体的24个设计指令+62条AI味检测（121,036星，Apache-2.0）'
url: impeccable-design-skills
category: software
link: https://github.com/pbakaus/impeccable
domain: github.com
brand: Impeccable
value: 免费开源（Apache-2.0）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 一条 npx impeccable install 装进 Claude Code、Cursor、Codex CLI、Copilot、Gemini CLI 或 OpenCode：24 个设计指令（polish、bolder、critique、audit 等）加 62 条确定性 AI 模板味检测规则，不需要 LLM 与 API Key
regions: '[全球] 本机 Node/npx 与一个支持的编码智能体；CLI 检测也可单独在终端或 CI 跑'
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
conditions: 要有 Node/npx 与支持的编码智能体（Claude Code、Cursor、Codex CLI、Copilot、Gemini CLI、OpenCode 等）；install 会改项目配置并装 hook，先看清它写了什么；live 模式只在本地 checkout 用，别注入线上站；62 条规则是启发式，误报要人工判断。
steps:
- 在项目根目录运行 npx impeccable install，重载编码工具
- 在智能体里跑 /impeccable init，按提示补齐 PRODUCT.md
- 用 /impeccable critique、audit 出评分与 P0–P3 问题，再 polish
- 要在 CI 拦住新问题就跑 npx impeccable detect --sarif src/
risk: 安装会写入技能与 hook 配置，先看清改动再提交；62 条规则是静态启发式，会有误报，最终仍要人看；live 模式只改本地 checkout，别对线上站开；项目迭代快，指令与规则数量会变。
source: GitHub pbakaus/impeccable（2026-12-03 实读：121,036 Stars、7,297 forks、Apache-2.0、npx impeccable install、/impeccable init、24 个指令、62 条确定性规则、支持 Claude Code / Cursor / Codex CLI / Copilot / Gemini CLI / OpenCode 等）+ 官网 impeccable.style
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] Impeccable: 24 design commands and 62 AI-slop rules for your coding agent (121,036 stars, Apache-2.0)'
value_en: Free (Apache-2.0)
highlight_en: 'One npx impeccable install adds it to Claude Code, Cursor, Codex CLI, Copilot, Gemini CLI or OpenCode: 24 design commands such as polish, bolder, critique and audit, plus 62 deterministic AI-slop rules that need no LLM and no API key'
regions_en: '[Global] Local Node and npx with a supported coding agent; the detector also runs on its own in a terminal or CI'
conditions_en: Needs Node and npx plus a supported coding agent (Claude Code, Cursor, Codex CLI, Copilot, Gemini CLI, OpenCode and others); install changes project config and adds a hook, so read what it writes; live mode is for a local checkout, never a deployed site; the 62 rules are heuristics and need human judgement on false positives.
risk_en: The install writes skills and hook configuration, so review the changes before committing. The 62 rules are static heuristics with false positives and still need a human eye. Live mode only edits a local checkout, so do not point it at a live site. The project moves fast, so the number of commands and rules changes.
body_en: 'Impeccable is a design vocabulary for coding agents. Run npx impeccable install in the project root, reload the agent and run /impeccable init; it reads the code and writes PRODUCT.md, and every later command works from that context. The 24 commands fall into groups: steer (bolder, quieter, distill, colorize, typeset, layout, animate, delight, overdrive), review (critique, audit), finish (polish, harden, clarify, adapt, optimize, onboard), iterate (live, generate) and setup (shape, init, document, extract). The 62 deterministic rules catch AI-template tells such as Inter everywhere, purple-to-blue gradients, cards nested in cards and gray text on colour, plus problems like cramped padding and skipped headings, all without an LLM. The CLI runs alone too: npx impeccable detect src/ or a rendered page, with --json, --github and --sarif output.'
steps_en:
- Run npx impeccable install in the project root and reload the coding tool
- Run /impeccable init in the agent and fill the gaps it asks about in PRODUCT.md
- Use /impeccable critique and audit to get a score and P0-P3 issues, then polish
- To block new issues in CI, run npx impeccable detect --sarif src/
source_en: GitHub pbakaus/impeccable read on 3 Dec 2026 (121,036 stars, 7,297 forks, Apache-2.0, npx impeccable install, /impeccable init, 24 commands, 62 deterministic rules, support for Claude Code, Cursor, Codex CLI, Copilot, Gemini CLI, OpenCode and others) plus impeccable.style
---
Impeccable 是给编码智能体用的设计词汇表：在项目根目录跑 npx impeccable install，重载智能体后执行 /impeccable init，它会读代码并写出 PRODUCT.md，之后的每条指令都按这份上下文工作。24 个指令分四组：steer（bolder、quieter、distill、colorize、typeset、layout、animate、delight、overdrive）、review（critique、audit）、finish（polish、harden、clarify、adapt、optimize、onboard）、iterate（live、generate）与 setup（shape、init、document、extract）。62 条确定性规则专门抓 Inter 字体、紫蓝渐变、卡片套卡片、彩色底灰字这类 AI 模板味，也查内边距过窄与标题跳级，纯规则、不用 LLM。CLI 可单独跑：npx impeccable detect src/ 或直接扫线上页面，支持 --json、--github 与 --sarif。
