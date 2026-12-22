---
title: '[全球]VisualCI免费档：每月2.5万credits，快照比对不再判CI失败'
url: visualci-free-25k-credits
category: cloud
link: https://visualci.com/docs/reference/credits/
domain: visualci.com
brand: VisualCI
value: 每月 25,000 credits（开源项目另加 100 万/月）
value_num: 1
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: VisualCI 是给 AI 编码 Agent 的视觉与快照回归测试：Free 档每月 25,000 credits、每月1日UTC 00:00 重置，用完当月只停止比对、不产生欠费；开源项目每个组织再加100万credits/月；快照检查1 credit、文本diff 5、图片diff 10、PDF每页绘制20，≥500快照的跑动整组未变只算1
regions: '[全球] 网页应用+CLI（Linux／macOS／Windows Git Bash），GitHub 登录即建号；官方未写地区限制'
kyc_level: none
identity_requirement: email
residency_requirement: none
phone_requirement: none
funding_requirement: none
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: GitHub 账号登录即建号并装 GitHub App 勾仓库；开源 100 万额度要求公开 GitHub 仓库+OSI 许可+项目设 public，自动认定、无需申请；CLI 限 Linux／macOS／Windows Git Bash，CI 里用项目 token；Free 档额度用完当月即停比对、不转欠费。
steps:
- 打开 visualci.com，用 GitHub 登录 app.visualci.com/github/install（登录即建账号），勾选要测的仓库
- 把 https://mcp.visualci.com/mcp 加进编码 Agent（Claude Code 可 claude mcp add --transport http visualci …）并登录
- 在项目 Tokens 页建 vci_ 项目 token，存进 CI 的 VISUALCI_TOKEN，在测试步骤后加 visualci upload
- 第一次 build 自动成为基线；之后有变化时让 Agent 用 get_build、get_snapshot 读 diff，再 review 批准或改码重推
- 用 get_organization 看本月已用额度与单价，估清一个大套件够不够跑
risk: '新产品，Free 档是否绑卡待核实；credits 按变化量烧，首次建基线图片 diff 10/张、PDF 每页 20，大套件一次吃掉 2.5 万；用完当月做不了比对，只能等 1 日重置。'
source_url: https://visualci.com/docs/reference/credits/
source: VisualCI 官方 Credits and plans 文档（2026-12-09 实读：Free 25,000 credits/月、1 日 UTC 零点重置、用完停比对、Free 档超出不欠费；快照检查 1／整组未变 1／文本 diff 5／图片 diff 10／PDF 每页 20；开源每个组织 100 万/月，须公开 GitHub 仓库+OSI 许可+项目设 public）｜官网首页与 Quick start（同日实读：MCP 地址、GitHub 登录建号、CLI 与 CI 提供方列表、Apache-2.0 自托管）｜隐私政策（2026-12-07 更新：VisualCI 是 DocSpring, Inc. 的产品）｜GitHub DocSpring/visualci（Apache-2.0，2026-12-08 仍在提交）
last_verified: '2026-12-09'
verified: true
draft: false
title_en: 'VisualCI free plan: 25,000 snapshot credits a month'
value_en: 25,000 credits a month (plus 1,000,000 for open source)
highlight_en: 'VisualCI is visual and snapshot testing for AI coding agents, and its Free plan gives 25,000 credits a month renewed at midnight UTC on the 1st, with comparisons stopped and nothing owed once they run out; open source projects get another 1,000,000 credits a month per organization, and a snapshot check costs 1 credit, a text diff 5, an image diff 10 and a drawn PDF page 20.'
regions_en: '[Global] Web app plus a CLI for Linux, macOS and Windows Git Bash; signing in with GitHub creates the account; no regional limits stated'
conditions_en: Signing in with a GitHub account creates the account, then the GitHub App picks the repositories; the open source allowance needs a public GitHub repository with an OSI licence and a public project, granted automatically with no application; the CLI runs on Linux, macOS and Windows Git Bash, and CI uses a project token; when the Free credits run out, comparisons stop for the month rather than billing you.
risk_en: 'A new product, with the card requirement unverified; credits burn by change volume, 10 per image diff and 20 per PDF page when building a baseline, so a big suite eats twenty-five thousand at once; once spent, no comparisons until the reset on the 1st.'
body_en: 'VisualCI is visual and snapshot regression testing built for AI coding agents. The PDFs, browser and mobile screenshots and JSON, HTML or text snapshots your tests produce are compared with an approved baseline, and a change does not fail CI: the build passes, the GitHub check waits, and the coding agent reads the base, head and diff images over MCP, then either approves the change as the new baseline or fixes the code and pushes again. One upload command takes everything your tests emit, and GitHub Actions, CircleCI, GitLab, Jenkins, Buildkite, Bitbucket, TeamCity, Semaphore, Travis CI and others are supported. The Free plan gives 25,000 credits a month, renewed at midnight UTC on the 1st, with a snapshot check at 1 credit, a text diff at 5, an image diff at 10 and a drawn PDF page at 20, and an unchanged group of a run of 500 or more snapshots at 1. Open source projects get another 1,000,000 credits a month per organization. Team is $29 a month for 1,000,000 credits, with packs at $15 per 500,000. The server, the CLI and the fingerprint library are Apache-2.0 and can be self-hosted with Postgres, an S3-compatible bucket and a machine for the renderers. It comes from DocSpring, the PDF form filling API company, whose GitHub organization holds the VisualCI source, and the product itself is still new.'
steps_en:
- Open visualci.com and sign in at app.visualci.com/github/install with GitHub, which creates the account, then pick the repositories to test
- Add https://mcp.visualci.com/mcp to your coding agent and sign in
- Create a vci_ project token on the project's Tokens tab, save it as VISUALCI_TOKEN in CI and add visualci upload after your tests
- The first build becomes the baseline automatically; when something changes, have the agent read the diff with get_build and get_snapshot, then approve it or fix the code
- Check get_organization for the credits used this month and what each thing costs before a large suite runs
source_en: 'VisualCI official Credits and plans documentation (read 9 December 2026: Free 25,000 credits a month renewed at midnight UTC on the 1st, comparisons stop when they run out and nothing is owed on Free; snapshot check 1, unchanged group 1, text diff 5, image diff 10, drawn PDF page 20; 1,000,000 credits a month per organization for open source projects linked to a public GitHub repository with an OSI licence and set public) + the home page and Quick start (read the same day: MCP endpoint, GitHub sign-in creating the account, CLI and CI providers, Apache-2.0 self-hosting) + the privacy policy (updated 7 December 2026: VisualCI is a product of DocSpring, Inc.) + GitHub DocSpring/visualci (Apache-2.0, still committing on 8 December 2026)'
brand_en: VisualCI
---
VisualCI 是给 AI 编码 Agent 用的视觉与快照回归测试服务：测试产出的 PDF、浏览器与手机截图、JSON／HTML／纯文本快照传上去，跟已批准的基线比对；变了不判 CI 失败，而是把 base、head 与 diff 图交给 Agent 经 MCP 读，逐条批准成新基线，或让它改码重推。CLI 一条命令收齐测试产物，GitHub Actions、CircleCI、GitLab、Jenkins、Buildkite、Bitbucket、TeamCity 等都能接。Free 档每月 25,000 credits：快照检查 1、文本 diff 5、图片 diff 10、PDF 每页绘制 20，≥500 快照的跑动先比哈希、整组未变只算 1；开源项目每个组织再加 100 万 credits/月。Team $29/月 100 万 credits，加量 $15／50 万。服务端、CLI 与指纹库按 Apache-2.0 开源，可用 Postgres + S3 兼容存储自托管。出品方是做 PDF 表单 API 的 DocSpring（visualci 源码就在它同一个 GitHub 组织下），产品本身还很新。
