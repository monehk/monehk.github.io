---
title: "alwaysdata 终身免费托管：1GB/256MB"
url: alwaysdata-free-plan
description: "alwaysdata Free 是 0 €/月的共享托管：1GB SSD、256MB 内存、可绑自有域名邮箱，但没有 root；不能营利、不能 24/7 常驻。"
category: cloud
date: 2026-12-05
verified: 2026-12-05
draft: false
read_note: "alwaysdata 价目页、帮助中心与法律声明，2026-12-05 读取；未写明的标待核实。"
title_en: "alwaysdata Free Plan for Life: 1 GB and 256 MB"
description_en: "alwaysdata's Free plan is a €0 shared host with 1 GB SSD, 256 MB RAM and mail on your own domain, but no root, no commercial use and no always-on services."
answer_en: "alwaysdata's Free plan is €0 a month for 1 GB of SSD, 256 MB of RAM, a quarter CPU and mail on your own domain, with no root access and no commercial use. It is one free account per person, no always-on background services, and a profile left unused is suspended and then deleted 30 days later. Quotas as published on alwaysdata's own pricing page, checked 5 December 2026."
read_note_en: "alwaysdata's pricing page, help center and legal notice, read 5 Dec 2026; anything not stated is marked unverified."
related_guides_en:
  - google-workspace-turkey-domain
body_en: |
  alwaysdata is a French managed-hosting provider whose pricing page lists a Free plan at 0 € a month, described as ad-free, for personal needs and available for life. It is shared hosting, not a VPS: you get a managed Linux account for sites, databases and domain email, with SSH but no root.

  ## The short answer: small, steady, rule-bound

  - **What you get**: 0 € a month: 1 GB SSD, 256 MB RAM, a quarter CPU and daily backups kept 3 days; sites live on an alwaysdata.net address, email can use your own domain. See Step 1.
  - **Who it suits**: Anyone who wants a long-term, no-cost home for a personal site, a learning project or light scripts, and is fine with a European datacenter and small quotas. See Step 3.
  - **The big catch**: No profit, no 24/7 background services, one free account per person; stop logging in and the profile is suspended, then deleted 30 days later. See Step 2.

  ## Step 1: what the Free plan includes

  - **1 GB SSD**: Files, email and databases share the 1 GB; backups don't count toward it.
  - **256 MB RAM, a quarter CPU**: The pricing page says the CPU share is also for life. Resources are isolated per account, and the platform lends idle accounts' resources to busy ones for a while.
  - **Sites and email**: On the Free plan, sites can only use the account's alwaysdata.net address; a custom domain for a site needs a paid plan. Email can use your own domain.
  - **Languages**: The docs list PHP, Python, Node.js, Ruby, Go, Java, .NET, Deno, Elixir, Lua and Rust; other interpreters can run as a user program.
  - **SSH, but no root**: Every plan includes SSH/SFTP plus a browser-based SSH; all plans are managed, so there's no root.
  - **Backups**: Files, databases and email are backed up nightly (Paris time); the Free plan keeps a rolling 3 days, stored in a separate datacenter a few kilometres away, run by another provider.
  - **Datacenter**: Servers are in the Paris region of France, mainly in third-party professional datacenters; alwaysdata runs its own network, with native IPv6.

  ## Step 2: what keeps it free for life

  From the help center's suspension page and the legal notice; breaking them can get the account suspended or deleted.

  - **Personal, not for profit**: No company website or company email, no ads that could earn money, and no selling goods or services on the site or by email.
  - **One free account per person**: Several free accounts aren't allowed, including across different alwaysdata profiles; one account can hold as many sites as you like.
  - **No 24/7 services**: No generic programs running 24/7 without user interaction, no resource-heavy apps and no heavy scraping. A site's process starts on the first request and, by default, stops after 30 idle minutes.
  - **Log in regularly**: Profiles under a year old must log in every 120 days, 1 to 4 years every 6 months, and 4 years or more once a year; miss it and the profile is suspended until you log in again.
  - **Deleted 30 days after suspension**: A suspended profile is deleted automatically after 30 days; the legal notice also says a free account can be suspended or deleted without notice if its legitimacy is disputed.

  ## Step 3: is it the right fit for you

  - **Good for**: A personal static site, blog or portfolio; PHP, Python or Node.js learning projects; practice apps with a small database; light scripts on scheduled tasks (minimum interval 1 minute); and personal email on your own domain.
  - **Not for**: Resource-heavy apps, and anything that needs root.
  - **Access from mainland China**: The servers are in France; latency and reachability vary by network and are unverified.

  ## Step 4: from sign-up to a live site

  1. Open alwaysdata's pricing page, click Subscribe under Free, and enter an email and password or continue with Google or Apple.
  2. The sign-up page includes a credit-card check; it says you won't be charged and that a card must be validated to continue, to limit abuse. Payments run through PayZen.
  3. In the admin panel at admin.alwaysdata.com, add a site under Web → Sites on the account's alwaysdata.net address; pick language versions under Environment or in the site settings.
  4. Set up a user under Remote access → SSH/SFTP, then connect with ssh \[account\]@ssh-\[account\].alwaysdata.net to upload code, or use SFTP.
  5. Add a database or domain email from the matching menu if you need one; they share the 1 GB with your files.
  6. Keep your own copy of anything important: platform backups sit in /home/\[account\]/admin/backup for just 3 days and can be restored under Advanced → Restore a backup.
  7. Put your next login deadline in a calendar (every 120 days in the first year) so the profile isn't suspended.

  ## FAQ

  - **What can the free alwaysdata plan host?**: 1 GB of SSD, 256 MB of RAM and a quarter CPU, with the site on an alwaysdata.net address or your own domain plus mail. It is a managed Linux account with SSH but no root.
  - **What does free cost me?**: No commercial use, no always-on services and one free account per person. An account that goes unused is suspended after a while and deleted 30 days later, and backups are kept only three days.
  - **Can I use it as a VPS?**: No. It is shared hosting, not a VPS: no root, no long-running processes, and the European datacentre latency is what it is. For something that runs all the time, see the free VPS comparison instead.

  ## Caveats and open questions

  > [!WARNING]
  > **Free doesn't mean unrestricted**: Signing up means agreeing to French law on digital content; spam, phishing, counterfeit sites or attacks launched from the servers lead to immediate suspension or termination.

  - **Going over quota**: The docs describe over-limit behaviour only for Private Cloud; what happens when the Free plan fills its 1 GB or runs out of memory is unverified.
  - **Card check**: Whether every sign-up must pass the card check, and which cards pass, is unverified.
  - **Webhook-style bots**: Whether a bot that only runs on incoming requests can be hosted long-term as a site isn't addressed in the docs; unverified.
  - **Upgrading and downgrading**: Plus starts at 5 € a month paid yearly or 6 € monthly, excluding tax, with 30 days free on the pricing page; moving back to the Free plan triggers no refund.

  ## Related on this site

  - [alwaysdata free hosting for life: 1 GB SSD / 256 MB RAM (personal use)](/en/d/alwaysdata-free-plan-for-life/): Specs, limits and risks.
  - [Free VPS in 2026: only Oracle and Google Cloud](/en/guides/free-vps-2026/)
  ## Sources

  - [Prices as light as air](https://www.alwaysdata.com/en/offers/): Free at 0 € a month for life: 1 GB, 256 MB, a quarter CPU, 3 days of backups.
  - [Prices: Public Cloud - Plus plans](https://help.alwaysdata.com/en/docs/admin-billing/billing/public-cloud-prices/): Specs and prices by plan; Free can't be used for profit, sites only on alwaysdata.net, no services.
  - [Suspended profile](https://help.alwaysdata.com/en/docs/admin-billing/profile/suspension/): Login deadlines for free accounts and what non-paying customers may not do.
  - [Miscellaneous questions](https://help.alwaysdata.com/en/docs/admin-billing/misc/): A suspended profile is deleted after 30 days.
  - [Backups](https://help.alwaysdata.com/en/docs/web-hosting/backups/): Daily backups, retention by plan, off-site storage and restores.
  - [alwaysdata architecture](https://help.alwaysdata.com/en/docs/technical-specifications/architecture/): Paris-region datacenters, its own network and per-account isolation.
  - [SSH](https://help.alwaysdata.com/en/docs/web-hosting/remote-access/ssh/): SSH on every environment; managed plans have no root.
  - [Languages](https://help.alwaysdata.com/en/docs/web-hosting/languages/): Supported languages and how versions are chosen.
  - [Limits](https://help.alwaysdata.com/en/docs/technical-specifications/limits/): General limits such as idle site stops and a 1-minute minimum for scheduled tasks.
  - [Legal notice](https://www.alwaysdata.com/en/terms-and-legal/): Free shared environment: an account can be suspended or deleted without notice if its legitimacy is disputed.
---
alwaysdata 是一家法国的托管云服务商，价目页上的 Free 档标着 0 €/月，写明面向个人需求、无广告、终身可用。它是共享托管，不是 VPS：给的是一个受管的 Linux 账号，能放站点、数据库和域名邮箱，也能 SSH 登录，但没有 root。

## 先说结论：小而稳的个人空间，规则比配额更要紧

- **给什么**：0 €/月：1GB SSD、256MB 内存、¼ CPU，每日备份留 3 天；站点挂在 alwaysdata.net 地址上，邮件可用自有域名。见「第一步」。
- **适合谁**：想要一个长期不花钱的地方放个人小站、学习项目或轻量脚本，能接受欧洲机房和较小配额的人。见「第三步」。
- **最大的坑**：不能营利、不能跑 24/7 常驻服务、一人只能有一个免费账户；长期不登录后台会被暂停，暂停 30 天后自动删除。见「第二步」。

## 第一步：先看免费档给什么

- **1GB SSD**：文件、邮件和数据库共用这 1GB；备份不计入配额。
- **256MB 内存、¼ CPU**：价目页写明 CPU 同样终身免费。资源按账号隔离，平台会把空闲账号的资源临时匀给正在高峰的账号。
- **站点与邮件**：免费档的站点只能建在账号自带的 alwaysdata.net 地址上，要绑自己的域名做站点得换付费档；邮件可以用自有域名。
- **语言**：官方列出 PHP、Python、Node.js、Ruby、Go、Java、.NET、Deno、Elixir、Lua、Rust，其他解释器可走 user program 自己跑。
- **SSH，但没有 root**：所有套餐都给 SSH/SFTP，也有网页版 SSH；全部是托管环境，不提供 root。
- **备份**：文件、数据库和邮件每天夜间（巴黎时间）备份，免费档滚动保留 3 天，存放在另一家服务商运营、相隔数公里的独立机房。
- **机房**：服务器在法国巴黎地区，主要放在第三方专业机房；alwaysdata 运营自己的网络，原生支持 IPv6。

## 第二步：搞清「终身免费」的前提

这些规则来自帮助中心的账户暂停页与法律声明，违反可能被暂停或删除。

- **只限个人、不能营利**：不能托管公司网站或公司邮箱，不能放可能带来收益的广告，也不能在站内或通过邮件直接卖商品或服务。
- **一人一个免费账户**：不允许开多个免费账户，在不同的 alwaysdata 资料下各开一个也不行；一个账户里站点数量不按个数限制。
- **不跑常驻服务**：不能托管无人交互、24/7 运行的通用程序，也不能跑高耗资源的应用或从服务器大量抓取。站点进程收到请求才启动，默认闲置 30 分钟后停止。
- **定期登录后台**：注册不满 1 年的每 120 天至少登录一次，1–4 年的每 6 个月一次，4 年以上每年一次；超期会被自动暂停，重新登录即恢复。
- **暂停 30 天后删除**：资料被暂停后 30 天会自动删除；法律声明还写明，账号合法性有疑问时可不经通知暂停或删除免费账户。

## 第三步：判断适不适合你

- **适合**：个人静态页、博客或作品集，PHP / Python / Node.js 学习项目，带小数据库的练手应用，按分钟级定时任务跑的轻量脚本（定时任务最短间隔 1 分钟），以及用自有域名收发的个人邮箱。
- **不适合**：流量或资源吃得多的应用，以及需要 root 权限的场景。
- **中国大陆访问**：机房在法国，访问延迟和可达性因网络而异，待核实。

## 第四步：从注册到站点上线

1. 打开 alwaysdata 价目页，在 Free 档点 Subscribe，填邮箱和密码，或用 Google / Apple 账号继续。
2. 注册页有一栏信用卡验证，页面写明不会扣费，提示为了限制滥用需要先验证一张卡才能继续；支付服务商为 PayZen。
3. 进管理后台 admin.alwaysdata.com，在 Web → Sites 添加站点，地址用账号自带的 alwaysdata.net；语言版本在 Environment 或站点设置里选。
4. 在 Remote access → SSH/SFTP 设好用户后，用 ssh \[账号\]@ssh-\[账号\].alwaysdata.net 登录上传代码；也可用 SFTP。
5. 需要数据库或域名邮箱就在后台对应菜单添加；记得它们和文件共用 1GB。
6. 重要数据自己另存一份：平台备份在 /home/\[账号\]/admin/backup，只留 3 天，可在 Advanced → Restore a backup 里恢复。
7. 在日历里记下下次登录后台的期限（首年每 120 天一次），避免被自动暂停。

## 常见问题

- **alwaysdata 免费档能放什么？**：1GB SSD、256MB 内存、¼ CPU，站点挂在 alwaysdata.net 地址上，也能绑自有域名做邮箱；是受管 Linux 账号，能 SSH，但没有 root。
- **免费的代价是什么？**：不能营利、不能跑 24/7 常驻服务、一人只能有一个免费账户；长期不登录后台会被暂停，暂停 30 天后自动删除，备份只留 3 天。
- **适合拿来跑 VPS 吗？**：不适合。它是共享托管，不是 VPS：没有 root、没有常驻进程，欧洲机房延迟也固定；要能一直跑的服务看站内免费的 VPS 对比。

## 提醒与待核实

> [!WARNING]
> **免费不等于不受约束**：注册即同意遵守法国关于数字内容的法律；发垃圾邮件、钓鱼、仿冒站点或从服务器发起入侵，会被立即暂停或终止。

- **超出配额会怎样**：官方只给了私有云的超限处理，免费档 1GB 用满或内存不够时的具体处理方式待核实。
- **信用卡验证**：是否每个注册者都必须验卡、哪些卡能通过，待核实。
- **Webhook 型机器人**：收到请求才运行的机器人能否按站点方式长期托管，官方未单独说明，待核实。
- **升级与降级**：Plus 年付 5 €/月起、月付 6 €/月起（不含税），价目页标有 30 天免费；从付费档改回免费档不退款。

## 站内相关

- [alwaysdata 终身免费托管：1GB SSD/256MB 内存（限个人）](/d/alwaysdata-free-plan-for-life/)：规格、限制与风险提示。
- [2026 年真正免费的 VPS：只剩 Oracle 和 Google Cloud](/guides/free-vps-2026/)

## 来源与参考

- [Prices as light as air](https://www.alwaysdata.com/en/offers/)：Free 档 0 €/月、终身可用、1GB / 256MB / ¼ CPU、3 天备份。
- [Prices: Public Cloud - Plus plans](https://help.alwaysdata.com/en/docs/admin-billing/billing/public-cloud-prices/)：各档规格与价格；Free 不能营利、站点只能用 alwaysdata.net 地址、不能跑服务。
- [Suspended profile](https://help.alwaysdata.com/en/docs/admin-billing/profile/suspension/)：免费账户的登录期限，以及对非付费客户的禁止事项。
- [Miscellaneous questions](https://help.alwaysdata.com/en/docs/admin-billing/misc/)：资料暂停 30 天后自动删除。
- [Backups](https://help.alwaysdata.com/en/docs/web-hosting/backups/)：每日备份、各档保留天数、异地机房与恢复入口。
- [alwaysdata architecture](https://help.alwaysdata.com/en/docs/technical-specifications/architecture/)：法国巴黎地区机房、自有网络与按账号隔离资源。
- [SSH](https://help.alwaysdata.com/en/docs/web-hosting/remote-access/ssh/)：所有环境都有 SSH，托管套餐不提供 root。
- [Languages](https://help.alwaysdata.com/en/docs/web-hosting/languages/)：支持的语言与版本选择方式。
- [Limits](https://help.alwaysdata.com/en/docs/technical-specifications/limits/)：站点闲置停止、定时任务最短 1 分钟等通用限制。
- [Legal notice](https://www.alwaysdata.com/en/terms-and-legal/)：免费共享环境：账号合法性有疑问时可不经通知暂停或删除。
