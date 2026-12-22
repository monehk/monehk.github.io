---
title: '[全球]KataBump免费翼龙面板机：308MB/716MB，Node.js与Python可跑常驻进程'
url: katabump-free-pterodactyl-panel
category: cloud
link: https://docs.katabump.com/faq/
domain: katabump.com
brand: KataBump
value: 308MB 内存 + 716MB NVMe，永久免费（付费 €1.50/月起）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Pterodactyl（翼龙）系面板主机，免费档 308MB 内存、716MB NVMe、25% CPU，免信用卡；支持 Node.js / Python 常驻、SFTP、网页 ZIP 上传与 git clone，启动命令可自行修改
regions: '[全球] 网页面板注册，机房在法国等地；免费档无需信用卡，每4天手动续期'
kyc_level: none
start: ''
end: ''
conditions: 免费档308MB/716MB NVMe/25% CPU，免信用卡；每4天手动续期（到期前2天内），逾期停服、停服1天后文件永久删除；仅SQLite免费；禁止self-bot等违规用途；支持自定义启动命令。
steps:
- 在 dashboard.katabump.com 注册（免费档不需要信用卡），新建一台免费服务器
- 选 Node.js 或 Python 运行时，上传 package.json + index.js（或 requirements.txt + main.py），也可用 SFTP 或控制台 git clone
- 到 control.katabump.com 的 Startup 页确认入口文件与启动命令
- 启动后在控制台看实时日志；每 4 天在面板点一次 Renew now 保号
risk: 续期窗口很短（到期前 2 天内才能点），忘记就停服并在 1 天后被永久删除，数据不可恢复；308MB 内存跑重一点的应用会 OOM 并被自动重启；免费档没有备份与 MariaDB；机房多在法国，晚高峰延迟一般；滥用或违反条款会封号。
source: KataBump 官方文档 FAQ / Plans / Renew Your Server（2026-11-21 核验：免费档 308MB / 716MB / 25%、每 4 天续期、停服 1 天后删除、Node 与 Python 支持）
last_verified: '2026-11-21'
verified: true
draft: false
title_en: '[Global] KataBump free Pterodactyl panel host: 308MB and 716MB, Node.js and Python long-running processes'
value_en: 308MB free, paid from 1.50 EUR
highlight_en: A Pterodactyl panel host whose free tier gives 308MB RAM, 716MB NVMe and 25% CPU with no credit card; Node.js and Python processes run long, with SFTP, web ZIP uploads, git clone and an editable start command
regions_en: '[Global] Register on the web panel with servers in France and elsewhere; no card, but renew every four days'
conditions_en: 308MB, 716MB of NVMe and 25% CPU with no card; renew every four days, within two of expiry, or lose the server and, a day later, the files permanently; SQLite only; self-bots and terms breaches banned; custom start commands supported.
risk_en: The renewal window is only the two days before expiry, and missing it suspends the server and deletes the files a day later with no recovery; 308MB runs out on heavier applications and triggers automatic restarts; free plans have no backups and no MariaDB; most nodes are in France, so latency is mediocre at peak times; abuse or terms violations lead to a ban.
body_en: 'Free Pterodactyl hosting: the free tier gives 308MB of RAM, 716MB of NVMe, 25% CPU and I/O 100 with no card, and the FAQ says the basic hosting plan is entirely free. Node.js (with package.json and index.js) and Python (requirements.txt and main.py) both work, running npm install or pip install on first start; files arrive by drag-and-drop ZIP up to 100MB, SFTP at fr-node-xx.katabump.fr:2022 with the server ID as the account, or git clone in the console, with environment variables, live logs and start-on-boot. The startup page switches Node or Python versions, entry files and dependencies. Renew manually every four days, only within two days of expiry, since expiry stops the server immediately and files are deleted for good a day later; paid plans renew automatically. Only SQLite is free, with MariaDB paid and external MongoDB Atlas welcome.'
steps_en:
- Register at dashboard.katabump.com without a card and create a free server
- Choose the Node.js or Python runtime and upload package.json plus index.js, or requirements.txt plus main.py, over SFTP or with git clone
- On the Startup tab at control.katabump.com confirm the entry file and start command
- Start the server and watch the live log; click Renew now in the panel every four days to keep it alive
source_en: 'KataBump official docs FAQ, Plans and Renew Your Server (checked 21 November 2026: free tier 308MB / 716MB / 25%, four-day renewal, deletion one day after suspension, Node and Python support)'
brand_en: KataBump
---
Pterodactyl（翼龙）面板的免费托管：免费档308MB内存、716MB NVMe、25% CPU、I/O 100，免信用卡，官方FAQ直接写「basic hosting plan is entirely free」。Node.js（package.json必填、index.js入口）与Python（requirements.txt+main.py）都支持，首次启动自动npm install/pip install；文件可网页拖拽ZIP（单文件100MB上限）、SFTP（sftp://fr-node-xx.katabump.fr:2022，账号是服务器ID）或控制台git clone；环境变量、实时日志、开机自启都有。Startup页可随时换Node/Python版本、改入口与依赖。续期：每4天手动续一次（只能在到期前2天内点），过期立刻停服，停服1天后文件永久删除；付费档自动续期。数据库只有SQLite免费，MariaDB要付费，可外接MongoDB Atlas。
