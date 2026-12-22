---
title: '[全球]Cloady免费容器云：0.5vCPU/1GB内存/5GB SSD，免绑卡'
url: cloady-free-tier
category: cloud
link: https://cloady.com/
domain: cloady.com
brand: Cloady（NeptoLab）
value: ≈ $5–7/月（0.5 vCPU + 1GB + 5GB）
value_num: 6
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 邮箱验证码登录即可开一个免费工作区，跑博客、Bot、小型 API、监控探针，自带 TLS 与 xxx.cloady.io 子域名，全程不绑卡
regions: '[全球] 免费档可用区EU1德国、USE1美东、USW1美西（日本区暂不接新免费应用）'
kyc_level: none
start: '2026-11-02'
end: ''
conditions: 需用可正常收信的真实邮箱注册（禁临时邮箱与批量注册）；免费额度整个工作区共享，多开应用会超；超出且未绑卡会提示升级，不会自动扣费；禁止挖矿、Tor、IRC；免费层/试用区域可能随时调整。
steps:
- 打开 cloady.com，用常用邮箱注册并完成验证码登录
- 系统自动建好工作区，点 Deploy 选择 GitHub 仓库 / 镜像 / 上传目录 / 模板
- 地区选 EU1、USE1 或 USW1，资源控制在工作区免费额度内，确认页面显示 $0.00/mo
- 部署完成后访问分配的 cloady.io 域名（Docker 镜像部署若默认端口识别不到，改用带 EXPOSE 的 Dockerfile 或 API 指定端口）
risk: 「永久免费」是社区说法，官网只承诺免费层 + 部分区域免费试用，有网友反馈已变成免费一个月，长期可用性未定；免费档资源很小，放大站点会超额度；日本区有工作区但免费应用受限，部署时要手选区域。
source_url: https://1a2x.com/t/762
source: Cloady 官网定价/免费层说明（2026-11-19 复核）+ 1A2X 社区 2026-11-13 实测贴（含限额与踩坑）
last_verified: '2026-11-19'
verified: true
draft: false
title_en: '[Global] Cloady free container cloud: 0.5 vCPU / 1GB RAM / 5GB SSD, no card'
value_en: ≈ $5–7/mo (0.5 vCPU + 1GB + 5GB)
highlight_en: Sign in with an email code and open a free workspace for blogs, bots, small APIs or uptime probes, with TLS and an xxx.cloady.io subdomain, and no card at any point
regions_en: '[Global] Free-tier regions EU1 Germany, USE1 US East and USW1 US West (Japan takes no new free apps)'
conditions_en: Register with a real mailbox that receives mail (temporary and bulk signups banned); the free quota is shared across the workspace, so extra apps exceed it; going over without a card prompts an upgrade rather than charging; mining, Tor and IRC are banned; free tiers and trial regions may change.
risk_en: '"Free forever" is a community claim — the official site only promises a free tier plus free trials in some regions, and users report it becoming free for one month, so long-term availability is unclear; the free specs are tiny, so a real site will exceed them; the Japan region has workspaces but restricted free apps, so choose the region manually.'
body_en: 'NeptoLab''s PaaS, much like Railway or Render, bills by declared CPU, RAM and SSD: a whole workspace within 0.5 vCPU, 1GB of RAM and 5GB of SSD costs $0 a month, with a card needed only beyond that. It deploys from GitHub pushes, Docker images, direct uploads or a template market (WordPress, Vaultwarden, Nginx Proxy Manager and more), gives every web app an xxx.cloady.io subdomain with TLS, and offers a REST API, CLI, Terraform and MCP. New terms apply to new accounts from 2 November 2026. Free regions are EU1 Germany, USE1 US East and USW1 US West, with Japan closed to new free apps and Singapore, the UK and India not yet open.'
steps_en:
- Open cloady.com, register with your usual email and complete the code login
- The workspace is created automatically; click Deploy and choose a GitHub repo, image, directory upload or template
- Pick EU1, USE1 or USW1, keep resources within the workspace's free quota and confirm the page shows $0.00/mo
- Open the assigned cloady.io domain after deployment (if a Docker image's port isn't detected, use a Dockerfile with EXPOSE or specify the port in the API)
source_en: Cloady official pricing and free-tier page (rechecked 2026-11-19) + a 1A2X community hands-on thread of 2026-11-13 (with limits and pitfalls)
---
NeptoLab的PaaS（类似Railway/Render），按声明的CPU、内存、SSD计费：整个工作区合计0.5 vCPU、1GB内存、5GB SSD以内为$0/月，超出才需绑卡付费。支持GitHub仓库推送自动部署、Docker镜像、直接上传目录与模板市场（WordPress、Vaultwarden、Nginx Proxy Manager等），每个Web应用自动分配xxx.cloady.io子域名与TLS，另有REST API、CLI、Terraform与MCP。新条款对新账号自2026-11-02生效。免费档可用区：EU1德国、USE1美东、USW1美西（日本区暂不接新免费应用；新加坡、英国、印度未开放）。
