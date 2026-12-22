---
title: '[全球]Altare Always Free：每团队永久免费6GB内存/1.5核/10GB磁盘，最多4台容器'
url: altare-always-free-container
category: cloud
link: https://altare.gg/en/help/getting-started/free-package
domain: altare.gg
brand: Altare
value: 6 GB RAM / 150% CPU / 10 GB 磁盘（$0，永久）
value_num: 10
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 官方帮助中心写明 Always Free 无试用期、不过期、不绑卡：6 GB 内存、1.5 核、10 GB 磁盘、最多 4 台服务器，外加 10 GB U3 对象存储与 1 GB KV；闲置不休眠，可跑 Node / Bun / Python 与 Docker 镜像
regions: '[全球] 官网英文站注册，邮箱即可；中国大陆直连偶有522/注册报错'
kyc_level: none
start: ''
end: ''
conditions: 每个team只有一份6GB/10GB池，多开账号违规（每人最多进2个team）；长时间占用（探针/挖矿）有封号DP；只能跑容器，不能挂宿主目录、不能跑特权镜像，部分端口映射受限。
steps:
- 打开 console.altare.gg 用邮箱注册（无需信用卡）
- 连 Discord（领 bolts 与每日奖励需要）
- 新建一台服务器，把 6 GB / 10 GB 资源集中给一台更稳
- 选 Node / Python / Minecraft 等模板起服务，注意不要跑特权容器
risk: 母机磁盘吃紧、免费容器随时可能被回收；挂探针/长期满负载有封号 DP；不是完整 VPS，特权镜像、宿主挂载都做不了；注册页偶发 522，需要换时间重试。
source_url: https://www.nodeseek.com/post-1066771-1
source: NodeSeek 情报帖（2026-11-19，含「注册不了 / 522」「挂探针封号」DP）+ Altare 官方帮助「Always Free」「Create an account」（2026-11-10 更新，2026-11-20 实读）+ aijp/jizhiku 实测
last_verified: '2026-11-21'
verified: true
draft: false
title_en: '[Global] Altare Always Free: 6 GB RAM, 1.5 cores and 10 GB disk per team forever, up to 4 containers'
value_en: 6 GB RAM / 150% CPU / 10 GB disk ($0, no expiry)
highlight_en: 'The help centre states the Always Free plan has no trial, no expiry and no card: 6 GB RAM, 1.5 cores, 10 GB disk and up to 4 servers, plus 10 GB of U3 object storage and 1 GB of KV; servers do not sleep when idle and can run Node, Bun, Python or Docker images'
regions_en: '[Global] Sign up on the English site with an email; mainland China occasionally sees 522 or signup errors'
conditions_en: Each team gets one 6GB/10GB pool, and extra accounts break the rules (two teams per person at most); long-running probes or mining have drawn bans; containers only, with no host directories, privileged images and some port mappings restricted.
risk_en: The host's disk is tight and free containers can be reclaimed; running probes or staying at full load has led to bans; it is not a full VPS, so privileged images and host mounts fail; registration sometimes returns 522 and needs retrying later.
body_en: 'A host for game servers, bots and small apps whose help centre says every team gets Always Free: 6GB (6,144 MiB) of RAM, 150% CPU (1.5 cores), 10GB of disk and four server slots shared as one pool you divide yourself, plus 10GB of U3 object storage (five buckets, ten keys) and 1GB of KV (3M reads and 300k writes a month). There is no trial, no expiry and no payment method, and idle servers do not sleep; templates cover Minecraft, Rust, CS:GO, TF2 and ARK, and Node.js, Bun and Python runtimes work. Bolts earned from daily rewards, AFK and invites buy more RAM and disk. The free tier also uses Edge Functions (ten functions, 3M requests a month), managed Postgres 17, MySQL 8.4 and Valkey, Docker apps, free game servers and voice servers (TeamSpeak, Mumble), and there is a temporary Altare Go machine (8GB, 4 CPUs, 40GB, up to 12 hours each, three at once or 15 on Plus). Eleven regions include Ashburn, Los Angeles, Frankfurt, London, Helsinki and Karlskrona.'
steps_en:
- Sign up at console.altare.gg with an email (no card needed)
- Link Discord to collect bolts and daily rewards
- Create one server and give it the full 6 GB and 10 GB, which is steadier than splitting
- Pick a Node, Python or Minecraft template and avoid privileged containers
source_en: NodeSeek thread (2026-11-19, including "cannot register / 522" and probe-ban reports) + Altare official help on the Always Free plan and account creation (updated 2026-11-10, read 2026-11-20) + aijp/jizhiku hands-on test
---
面向游戏服/Bot/小应用的托管平台，帮助中心写明每个team默认Always Free：6GB（6,144 MiB）内存、150% CPU（1.5核）、10GB磁盘、4个server slot，共用一个资源池自行分配；另送10GB U3对象存储（5桶、10把key）与1GB KV（每月300万读/30万写）。无试用期、不过期、不要付款方式，服务器闲置也不休眠；支持Minecraft全家桶、Rust、CS:GO、TF2、ARK等模板及Node.js/Bun/Python运行时。扩容可用bolts（每日奖励、AFK、邀请）换内存与磁盘。免费档还可用Edge Functions（10个函数/300万请求月）、托管Postgres 17/MySQL 8.4/Valkey、Docker应用、免费游戏服与语音服（TeamSpeak/Mumble）；另有临时机Altare Go（8GB/4CPU/40GB，每台最长12小时、同时3台，Plus 15台）。11个区域含Ashburn、洛杉矶、法兰克福、伦敦、赫尔辛基、卡尔斯克鲁纳。
