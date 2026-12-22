---
title: '[全球]Leaflow免费云监控：主机+网页检查+告警+SLO+公开状态页，免绑卡'
url: leaflow-free-monitoring
category: cloud
link: https://leaflow.net/zh/products/monitoring/
domain: leaflow.net
brand: Leaflow
value: $0（监控、状态页与DNS全免费）
value_num: 5
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 官方写明主机监控、网页检查、告警、SLO与公开状态页全免费；机器不用开放入站端口，Agent主动上报，可绑自有域名发布状态页，注册免绑卡
regions: '[全球] 官网中英文站邮箱注册，控制台在console.leaflow.net；监控Agent仅x86_64'
kyc_level: none
start: ''
end: ''
conditions: 需注册Leaflow账号；监控Agent只支持Debian 13+/Ubuntu 24.04+的x86_64机器；被动采集要在主机放行10050端口；免费额度上限官方未公布。
steps:
- 打开leaflow.net注册账号（免绑卡），进console.leaflow.net
- 在监控里登记主机，选主动上报并复制Agent配置到机器上执行
- 按机器实际装的服务勾选对应模板（Docker/Nginx/GPU等）
- 加网页检查与告警通知人，需要对外时绑定自有域名发布状态页
risk: 国内厂商的免费SaaS，免费额度上限与长期政策未公开；Fleet的sudo自动审查明确按模型API用量计费，别开成默认；监控数据保存在厂商侧；需要一台常驻机器跑Agent。
source_url: https://www.nodeloc.com/t/topic/118911
source: Leaflow官方「监控」产品页（2026-11-24 实读：免费的云监控服务，主机监控/网页检查/告警/SLO/状态页全不收费）+ 官方在 NodeLoc 的发布帖（2026-11-22，称Fleet、监控、状态页与DNS全部免费、免绑卡）
last_verified: '2026-11-24'
verified: true
draft: false
title_en: '[Global] Leaflow free cloud monitoring: hosts, URL checks, alerts, SLO and a public status page with no card'
value_en: $0 (monitoring, status pages and DNS free)
highlight_en: The official page says host monitoring, URL checks, alerts, SLO tracking and public status pages are all free; hosts need no inbound ports because the agent reports outward, the status page can use your own domain and signup takes no card
regions_en: '[Global] Sign up with an email on the Chinese or English site and use console.leaflow.net; the monitoring agent is x86_64 only'
conditions_en: Register a Leaflow account; the monitoring agent supports only x86_64 machines on Debian 13+ or Ubuntu 24.04+; pull mode needs port 10050 open; the free-tier limits are not published.
risk_en: A free SaaS from a mainland Chinese vendor whose free-tier limits and long-term policy are unpublished; Fleet's automatic sudo review is explicitly billed by model API usage, so do not enable it by default; monitoring data sits with the vendor; a machine must stay online to run the agent.
body_en: Leaflow's monitoring product page states that host monitoring, URL checks and alerts, SLO and error-budget tracking and public status pages cost nothing, and that hosts do not need to open any inbound port. The agent runs in push mode by default (the first reading usually appears within a minute) or pull mode (port 10050 must be open); templates cover CPU, memory, disk and network, systemd, Docker, Nginx, PHP-FPM, certificate expiry, S.M.A.R.T., NVIDIA GPUs, ICMP and Proxmox VE. URL checks run every 60 seconds by default and can validate status codes, body keywords, redirects and response time across multi-step sessions that share a session. Status pages can be bound to your own domain, and the vendor's launch post on NodeLoc adds that DNS and the Fleet machine fleet are not charged separately and that signup needs no card.
steps_en:
- Sign up at leaflow.net without a card and open console.leaflow.net
- Register the host under monitoring, choose push mode and run the generated agent command on the machine
- Tick the templates for what the machine actually runs (Docker, Nginx, GPU and so on)
- Add URL checks and alert recipients, then bind your own domain if the status page should be public
source_en: 'Leaflow official monitoring product page (read 2026-11-24: free cloud monitoring, with host monitoring, URL checks, alerts, SLO and status pages at no charge) + the vendor''s launch post on NodeLoc (2026-11-22, saying Fleet, monitoring, status pages and DNS are all free and need no card)'
brand_en: Leaflow
---
Leaflow「监控」产品页写明：主机监控、网页检查与告警、SLO与错误预算、公开状态页全都不收费，主机不需要开放任何入站端口。Agent有主动上报（默认采集，通常一分钟内出首条读数）与被动采集（需放行10050）两种；模板覆盖CPU/内存/磁盘/网络、systemd、Docker、Nginx、PHP-FPM、证书到期、S.M.A.R.T.、NVIDIA GPU、ICMP与Proxmox VE。网页检查默认每60秒一次，可校验状态码、正文关键词、重定向与响应时间，多步检查共用会话。状态页可绑自有域名；官方在NodeLoc的发布帖另称DNS与Fleet机器舰队也不单独收费，注册免绑卡。
