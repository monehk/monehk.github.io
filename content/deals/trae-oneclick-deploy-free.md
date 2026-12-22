---
title: '[中国区]TRAE一键部署限免：静态站/Node应用免费上线，单站10GB/日'
url: trae-oneclick-deploy-free
category: cloud
link: https://docs.trae.cn/ide_deploy-artifacts
domain: trae.cn
brand: TRAE
value: 单站 10GB/日 + 100 QPS（限免，$0）
value_num: 0
cost: 免费试用
value_tier: low
utility: false
backlogged: false
highlight: 用 TRAE 的「一键部署」把页面或 Node 应用直接发到公网：限免期间站点运行不扣积分，单站 10GB/日、100 QPS，自带子域名与 HTTPS
regions: '[中国区] TRAE国内版客户端（Agent窗口→我的站点），手机号注册'
kyc_level: none
start: ''
end: ''
conditions: 需TRAE国内版账号（手机号注册）；只支持静态网页与Node.js 20全栈应用，不支持数据库、Python/Java/Go；单站10GB/日、100 QPS，静态99文件/50MB；用traesite.cn子域名，不能绑自有域名与备案；限免结束时间未公布。
steps:
- 装 TRAE 国内版客户端并用手机号登录，打开 Agent 窗口的「我的站点」
- 点「新建部署」，或在对话里加「一键部署」插件并指定要发布的产物
- 按提示选「新建还是复用」「私有还是公开」，等构建完成拿到链接
- 进站点详情切「所有人可见」、改 URL、看流量；不用了就暂停，免得限免结束后继续扣积分
risk: 「限免」随时可能结束，结束后站点运行按积分计费，忘了暂停会一直烧额度；只给平台子域名、不能备案绑定自有域名；单站 10 GB/日与 100 QPS 做不了正式业务；带数据库或非 Node 后端的项目部署不了；默认是私有链接，分享前记得切公开。
source_url: https://www.free8.net/thread-291606-1-1.html
source: free8.net「快去造trae我的站点功能」（2026-11-19）+ TRAE 官方文档「产物部署」与官方社区教程（2026-11-21 核验）
last_verified: '2026-11-21'
verified: true
draft: false
title_en: '[China] TRAE one-click deploy free period: static sites and Node apps online, 10 GB a day per site'
value_en: 10 GB a day and 100 QPS per site (free period, $0)
highlight_en: 'TRAE''s one-click deploy publishes a page or Node app to the public web, and during the free period a running site costs no credits: 10 GB a day and 100 QPS per site, on a platform subdomain with HTTPS.'
regions_en: '[CN] The TRAE China client (agent window, then My Sites) with a mobile-number signup'
conditions_en: A TRAE China account with a mobile number; static pages and Node.js 20 full-stack apps only, with no databases or Python, Java or Go; 10GB a day and 100 QPS per site, and 99 files or 50MB static; a traesite.cn subdomain with no custom domains or ICP filing; the free period's end is unannounced.
risk_en: The free period can end at any time, after which a running site consumes credits, and a site left running keeps spending them. Only a platform subdomain is offered, with no custom domain or ICP filing. 10 GB a day and 100 QPS per site are not enough for a real service. Projects with a database or a non-Node backend cannot be deployed. Links are private by default, so switch to public before sharing.
body_en: 'TRAE, ByteDance''s AI coding IDE, builds one-click deploy into its client: tell the agent to deploy and a finished page or Node app is packaged, built and published with a traesite.cn link, after which you can change the address, access level, roll back versions and watch traffic and logs. The docs say sites run continuously and that running normally costs credits, waived during the current free period. A community tutorial of 12 November gives the limits: 10GB a day and 100 QPS per site, static publishing of up to 99 files or 50MB (larger goes to remote-build dynamic hosting), static output and Node.js 20 full-stack apps only, no databases and no custom domains. Access defaults to private, so switch to public or visitors see a blank page.'
steps_en:
- Install the TRAE China desktop client, sign in with a phone number, and open My Sites in the Agent window
- Click New deployment, or add the one-click deploy plugin in the conversation and point it at the artifact
- Answer whether to reuse or create a site and whether it is private or public, then wait for the build and the link
- In the site details switch to visible to everyone, change the URL, watch traffic, and pause the site when you are done so it does not bill credits after the free period
source_en: free8.net thread on TRAE site building and deployment (2026-11-19) plus the official TRAE deploy documentation and the official community tutorial (checked 2026-11-21)
---
TRAE（字节的AI编程IDE）把「一键部署」做进客户端：写完的网页或Node应用，在Agent里说一句「部署上线」，平台打包构建并发到公网，给traesite.cn链接，之后可改地址、切访问权限、回滚版本、看流量与日志。官方文档：站点持续运行，运行期间本来消耗积分，当前限免期暂不消耗。官方社区11-12教程给规格：单站单日10GB流量、100 QPS，静态发布最多99个文件/50MB（超了自动改走远程构建的动态托管），只接静态产物与Node.js 20全栈应用，不能带数据库，也不能绑自己的域名。默认权限「仅自己可见」，要给别人看必须手动切「所有人可见」。
