---
title: '[全球]Waifly永久免费Node.js面板机：300MB内存+1GB存储+1个MySQL'
url: waifly-free-nodejs-panel
category: cloud
link: https://waifly.com/guides/free-nodejs-hosting
domain: waifly.com
brand: Waifly
value: 300MB 内存 + 1GB 存储 + MySQL，永久 €0（付费 €4/月起）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 法国巴黎的 Pterodactyl 面板主机，免费档永久 €0、免绑卡、不限时长：300MB 内存、30% vCPU、1GB 存储、1 个 MySQL 库与 1 个端口，有实时控制台、网页文件管理、SFTP、计划任务与备份；服务器离线满 3 天会被暂停
regions: '[全球] 网上面板注册（dash.waifly.com），机房在法国巴黎FR1/FR2'
kyc_level: none
start: ''
end: ''
conditions: 免费档300MB/30% vCPU/1GB/1个MySQL/1个端口，永久€0、免信用卡、不限时长；离线超过3天自动暂停；一人一账号；无root与SSH，只能通过面板、SFTP与MySQL管理。
steps:
- 在 dash.waifly.com 注册账号（免费档无需信用卡）
- 进 Servers 点 Create，选 NodeJS Egg 与 FR1 / FR2 机房，免费额度自动套用
- 上传项目（带 package.json），在 Startup 页设置入口文件与启动命令
- 启动后在实时控制台看 npm install 与运行日志；保持服务器在线，离线 3 天会被暂停
risk: 没有 root 与 SSH，装不了系统包；300MB 内存是硬上限，构建型任务与 Puppeteer 跑不了；离线 3 天会被暂停，需要保持进程活跃；一人一账号，多开会被自动检查处理；只有巴黎机房，亚洲访问延迟偏高。
source: Waifly 官方免费 Node.js 托管说明（2026-08-12 更新，创始人撰写：300MB / 1GB / MySQL、永久免费、离线 3 天暂停、一人一账号）+ Waifly 官网中文页与 docs.waifly.com
last_verified: '2026-11-21'
verified: true
draft: false
title_en: '[Global] Waifly permanent free Node.js panel host: 300MB RAM, 1GB storage and one MySQL database'
value_en: 300MB + 1GB + MySQL
highlight_en: 'A Pterodactyl panel host in Paris with a permanent free tier at zero cost, no card and no time limit: 300MB RAM, 30% of a vCPU, 1GB storage, one MySQL database and one port, plus a live console, web file manager, SFTP, scheduled tasks and backups; a server offline for three days is suspended'
regions_en: '[Global] Register on the web panel at dash.waifly.com; servers in Paris FR1 and FR2'
conditions_en: Free means 300MB, 30% vCPU, 1GB, one MySQL and one port at €0 forever with no card or hour limit; offline over three days pauses it; one account per person; no root or SSH, only the panel, SFTP and MySQL.
risk_en: No root and no SSH means no system packages; 300MB is a hard ceiling, so builds and Puppeteer do not run; three days offline suspends the server, so the process must stay active; one account per person is enforced by automated checks; only Paris nodes are available, so latency from Asia is high.
body_en: 'Free Node.js hosting from a French team: the free tier is €0 forever rather than a trial, with no expiry, no card and no monthly hour limit, so a process can run continuously. It gives 300MB of RAM, 30% of a core, 1GB of storage, one MySQL database and one port in a Pterodactyl container on Proxmox and Docker, without root or SSH but with a live console, a browser file manager with an editor, SFTP, cron jobs, backups and DDoS protection. Register at dash.waifly.com, create a server with the NodeJS egg in Paris, and a package.json triggers npm install on start, with the entry point set on the Startup page and the port supplied by environment variable. Point an A record at the server IP and register it for automatic Nginx config. Discord and Telegram bots, Express or Fastify APIs, scrapers and webhooks fit in 300MB, while Next.js builds, Puppeteer and transcoding need the €4 a month Nano tier. A server offline over three days is paused, and one account per person is enforced against duplicates.'
steps_en:
- Register at dash.waifly.com, since the free tier needs no credit card
- Open Servers, click Create, choose the NodeJS Egg and the FR1 or FR2 location, and the free limits apply automatically
- Upload the project with its package.json and set the entry file and start command on the Startup tab
- Start it and read the npm install output and logs in the live console; keep the server online, since three days offline suspends it
source_en: 'Waifly official free Node.js hosting guide (updated 12 August 2026, written by the founder: 300MB, 1GB, MySQL, permanently free, three-day offline suspension, one account per person) + Waifly official site and docs.waifly.com'
brand_en: Waifly
---
法国团队做的免费Node.js托管：免费档永久€0，不是试用，没有到期日、不需信用卡、没有每月时长限制，进程可一直跑。给300MB内存、30%单核CPU、1GB存储、1个MySQL、1个端口，容器跑在Pterodactyl面板下（Proxmox+Docker），没有root与SSH，但有实时控制台、带编辑器的网页文件管理、SFTP、计划任务与备份、DDoS防护。用法：dash.waifly.com注册→Servers建服→选NodeJS Egg与巴黎FR1/FR2；带package.json启动时自动npm install；Startup页把入口指向主文件，端口以环境变量提供。绑域名把A记录指向服务器IP后登记，系统自动生成Nginx配置。能装Discord/Telegram机器人、Express/Fastify API、定时抓取、Webhook；Next.js构建、Puppeteer、音视频转码得上€4/月Nano档。规则：服务器离线超过3天自动暂停；一人一账号，重复注册开小号会被处理。
