---
title: '[全球]follow-builders：每日AI Builder动态与播客日报Skill，免API Key（7,200星）'
url: follow-builders-digest-skill
category: software
link: https://github.com/zarazhangrui/follow-builders
domain: github.com
brand: follow-builders
value: 免费（Agent Skill）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 面向 OpenClaw、Claude Code 等智能体的免费 Skill：服务端每天抓 6 档 AI 播客、26 位 AI Builder 的 X 动态与 Anthropic Engineering／Claude Blog，用户端不用配 X/YouTube API Key 就能生成中／英／双语日报或周报
regions: '[全球] 在 OpenClaw 或 Claude Code 里装 Skill；要联网拉中心 feed，投递支持 Telegram、Discord、WhatsApp、邮件或对话内'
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
conditions: 要有一个 AI 智能体（OpenClaw、Claude Code 等）与 Node 环境；安装后需联网拉中心 feed；Telegram 或邮件投递的密钥存在本机 ~/.follow-builders/.env；仓库没有 LICENSE 文件，商用与二次分发前先问作者；内容来自公开网页与公开帖子，能不能抓到取决于作者的中心服务。
steps:
- git clone 仓库到 ~/skills/follow-builders 或 ~/.claude/skills/follow-builders
- 进 scripts 目录跑 npm install
- 在智能体里说 set up follow builders 或 /follow-builders，按提示选频率、语言与投递
- 要改摘要风格就说出来，或直接改 prompts/ 下的提示词文件
risk: 依赖作者的中心服务，feed 停更或改接口就用不了；仓库没有 LICENSE 文件，二次分发前先确认授权；摘要质量取决于智能体与提示词，长播客可能压缩过度；Telegram 或邮件密钥存本机，换机要重配；26 位 Builder 名单由作者集中维护，不能自己加人。
source: GitHub zarazhangrui/follow-builders（2026-12-03 实读：7,200 Stars、918 forks、创建 2026-03-14、默认分支 main、仓库元数据无 License；README 列出 6 档播客、26 位 Builder、Anthropic Engineering 与 Claude Blog、中心 feed 与免 API Key 的说明）
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] follow-builders: a daily AI-builder and podcast digest skill with no API keys (7,200 stars)'
value_en: Free (agent skill)
highlight_en: 'A free skill for OpenClaw, Claude Code and similar agents: the author''s server already collects 6 AI podcasts, 26 AI builders on X and the Anthropic Engineering and Claude Blog feeds, so your agent needs no X or YouTube API key to produce a daily or weekly digest in English, Chinese or both'
regions_en: '[Global] Install it in OpenClaw or Claude Code; it fetches a central feed online and can deliver to Telegram, Discord, WhatsApp, email or the chat'
conditions_en: An AI agent (OpenClaw, Claude Code or similar) and Node are required; after installation it needs internet access to fetch the central feed; Telegram or email delivery keys stay in ~/.follow-builders/.env on your machine; the repository has no LICENSE file, so ask the author before commercial use or redistribution; content comes from public pages and posts and depends on the author's central service.
risk_en: It depends on the author's central service, so it stops working if the feed stalls or changes. The repository has no LICENSE file, so confirm permission before redistributing. Summary quality depends on the agent and prompts, and long podcasts can be over-compressed. Telegram or email keys live on your machine and must be set again on a new device. The list of 26 builders is curated centrally and cannot be extended locally.
body_en: follow-builders is an information-digest skill built on the idea of following builders rather than influencers. The author's central service collects 6 AI podcasts (Latent Space, Training Data, No Priors, Unsupervised Learning, The MAD Podcast and AI & I), posts from 26 AI builders on X, and full articles from the Anthropic Engineering and Claude Blog into one daily feed. Your agent makes a single HTTP request for that feed and turns it into a daily or weekly digest using plain-text prompt files, so it spends none of your own X or YouTube quota and needs no API key. Install it by cloning the repository into ~/skills/follow-builders for OpenClaw or ~/.claude/skills/follow-builders for Claude Code, running npm install in scripts, then saying set up follow builders in the chat and choosing frequency, language and delivery. The summary style can be changed in conversation or by editing the English prompt files under prompts/.
steps_en:
- Clone the repository into ~/skills/follow-builders or ~/.claude/skills/follow-builders
- Run npm install inside the scripts folder
- Tell the agent set up follow builders or /follow-builders and pick frequency, language and delivery
- Change the summary style in conversation or by editing the prompt files under prompts/
source_en: GitHub zarazhangrui/follow-builders read on 3 Dec 2026 (7,200 stars, 918 forks, created 14 Mar 2026, default branch main, no License in the repository metadata; README lists 6 podcasts, 26 builders, Anthropic Engineering and Claude Blog, the central feed and the no-API-key setup)
---
follow-builders 是一个「跟 Builder、不跟网红」的信息聚合 Skill：作者的中心服务每天抓 6 档 AI 播客（Latent Space、Training Data、No Priors、Unsupervised Learning、The MAD Podcast、AI & I）、26 位 AI Builder 的 X 动态，以及 Anthropic Engineering 与 Claude Blog 的全文，整理成一个中心 feed；你的智能体只发一次 HTTP 请求取这份 feed，再用提示词文件把内容压成日报或周报，不消耗你自己的 X/YouTube 额度，也不用配任何 API Key。安装方式是把仓库 clone 到 ~/skills/follow-builders（OpenClaw）或 ~/.claude/skills/follow-builders（Claude Code）后在 scripts 里 npm install，然后在对话里说「set up follow builders」按提示选频率、语言与投递方式。摘要风格可以在对话里改，也可以直接改 prompts/ 下的纯英文提示词。
