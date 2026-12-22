---
title: '[中国区]宝塔面板新用户装13.2.0免费领一年期DV商用SSL证书：限4,000张，2026-11-30 前'
url: bt-panel-new-user-free-dv-ssl
category: cloud
link: https://docs.bt.cn/notices/bt-panel-13-2-0-free-ssl/
domain: bt.cn
brand: 宝塔面板
value: 一年期DV单域名商用证书1张（同类约¥100/年）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 新注册宝塔账号首次安装并登录Linux面板正式版13.2.0，在「SSL→证书管理→商用SSL」点领取即可，限量4,000张；签发截止12/30，领了不必马上签发
regions: '[中国区] 宝塔官网新注册账号；需一台可root的Linux服务器装面板'
kyc_level: none
identity_requirement: email
residency_requirement: none
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- CN
start: ''
end: '2026-11-30'
conditions: 必须是宝塔官网新注册账号，且首次安装并登录Linux面板正式版13.2.0；限量4,000张先到先得，11-30 23:59前领取，12-30 23:59前须完成域名验证并签发，否则权益自动注销；每账号限1张，暂不支持.su后缀域名。
steps:
- 在宝塔官网下载并安装Linux面板正式版13.2.0（root执行安装命令）
- 浏览器登录面板，绑定新注册的宝塔账号
- 进「SSL→证书管理→商用SSL」点「点击领取」
- 在列表里点「完善资料」，填域名、验证方式与联系人信息
- 按提示添加CNAME解析或放验证文件，点「验证域名」等CA复核
- 状态变为「已签发」后点「部署」启用站点HTTPS
risk: 领取不等于已签发，域名验证或CA复核失败就拿不到证书；限量4,000张，热门时段可能提前领完；面板需装在有公网IP的服务器，用文件验证还要站点能通过80/443访问；证书仅一年，到期要自行续用或换免费证书（如Let's Encrypt）；.su域名不支持。
source_url: https://www.nodeloc.com/t/119384
source: 宝塔官方文档《新用户首次安装宝塔面板13.2.0免费领取DV单域名商用SSL证书》（2026-11-26实读：限量4,000张、领取截止11-30 23:59、签发截止12-30 23:59、每账号1张、不支持.su）+ NodeLoc官方推广帖2026-11-25；2026-11-27复核：docs.bt.cn 公告仍在，4,000 张、领取截止 2026-11-30 23:59、签发截止 2026-12-30 未变；2026-11-28 复核：docs.bt.cn 公告仍写「限量 4,000 张，领取截止 2026 年 11 月 30 日 23:59，签发截止 2026 年 12 月 30 日 23:59」，名额未耗尽
last_verified: '2026-11-28'
verified: true
draft: false
title_en: '[China] BT Panel: new users on 13.2.0 get a free one-year commercial DV SSL certificate (4,000 only, ends Nov 30)'
value_en: Free DV SSL cert
highlight_en: A newly registered BT Panel account that installs and signs in to Linux panel 13.2.0 for the first time claims it under SSL, Certificate management, Commercial SSL; only 4,000 are issued, and the certificate can be issued later, until Dec 30.
regions_en: '[China] Newly registered BT Panel accounts; needs a Linux server you can access as root'
conditions_en: 'You must be a newly registered BT Panel account and install and sign in to Linux panel official release 13.2.0 for the first time. Only 4,000 certificates are available, first come first served: claim by 23:59 on 30 November and finish domain validation and issuance by 23:59 on 30 December or the entitlement is cancelled. One per account, and .su domains are not supported.'
risk_en: 'Claiming does not mean the certificate is issued: if domain validation or the CA review fails you get nothing. Only 4,000 are available and they can run out early. The panel needs a server with a public IP, and file validation needs the site reachable over port 80 or 443. The certificate lasts one year, so you have to renew or switch to a free one later. .su domains are not supported.'
body_en: 'A new-user benefit for BT Panel 13.2.0: after a newly registered account installs and signs in to the Linux panel official release for the first time, the SSL section opens a Commercial SSL tab under Certificate management with a claim button that grants one one-year single-domain commercial DV certificate. After claiming, open the record and fill in the domain (pick an existing site or enter a single domain), the validation method (DNS CNAME is recommended) and the contact details, then add the CNAME record or place the validation file. Once the status shows as issued, deploy it and the site has HTTPS.'
steps_en:
- Download and install Linux panel official release 13.2.0 from the BT Panel site as root
- Sign in to the panel in a browser and bind your newly registered BT Panel account
- Open SSL, Certificate management, Commercial SSL and press claim
- Open the new record, add the domain, validation method and contact details
- Add the CNAME record or place the validation file, then run domain validation and wait for the CA review
- Deploy the certificate once the status reads issued
source_en: BT Panel official notice on the free DV certificate for new 13.2.0 users, read on 26 November 2026 (4,000 certificates, claim by 30 November 23:59, issuance by 30 December 23:59, one per account, no .su domains) plus the official NodeLoc promotion post of 25 November 2026
brand_en: BT Panel
---
宝塔面板13.2.0新用户权益：新注册账号首次安装并登录Linux面板正式版后，在左侧「SSL」里切到「证书管理→商用SSL」页签会弹出权益窗口，点「点击领取」就得到一张一年期指定DV单域名商用SSL证书。领取后到商用SSL列表里点「完善资料」，填域名（可从现有站点选或自定义单域名）、验证方式（推荐DNS的CNAME解析）与联系人信息，再按提示加CNAME或放验证文件，状态变成「已签发」后一键部署即可给站点开HTTPS。
