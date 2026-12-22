---
title: '[全球]eSimNote免费领1GB/10天eSIM：实测无法下载，二维码是前端伪造（勿用）'
url: esimnote-free-1gb-esim
category: esim
link: https://esimnote.com/claim.php
domain: esimnote.com
brand: eSimNote
value: 1GB / 10天流量（≈$5，实测领不到）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 实测无法领取并转入归档：2026-11-25 实读 claim.php 与内联 JS，分享解锁只是打开分享窗后 2 秒无条件显示「Share Verified!」，30 秒进度条走完由 「// Generate Dummy QR」 用 api.qrserver.com 现画一张二维码，内容是编造的 「LPA:1$esimnote.com$TRIAL-<时间戳>」，页面没有任何 form、fetch 或后端接口，扫码装不上；详情页保留备查，替代方案见页面顶部的同分类推荐
regions: '[全球] 12个目的地：美国、欧洲33国、英国、德国、法国、西班牙、意大利、加拿大、澳大利亚、日本、土耳其、新加坡；不含中国大陆（首页付费套餐才有中国 $2.50/GB）'
kyc_level: none
identity_requirement: none
phone_requirement: none
platform_requirement:
- android
- ios
geo_restriction:
- GLOBAL
vowifi: n/a
has_number: false
start: ''
end: '2026-11-24'
conditions: 【已归档，无法领取】历史条件：需支持 eSIM 的手机（页面自列 iPhone XS–14、三星 S20–S23、Pixel 3–7、华为 P40 等）；流程要求先把链接分享给 1 位好友才解锁二维码；12 个目的地均不含中国大陆。
steps:
- 打开 esimnote.com 首页点 Claim Free 1GB，进入 claim.php
- 选目的地（美国、欧洲 33 国、英国、德法西意、加澳日土新），点 Continue
- 点 WhatsApp / Facebook / Messenger 分享，等 2 秒「Share Verified!」后点 Generate QR Code
- 等 30 秒进度条走完会出一张二维码，但这只是前端画的假图，扫了装不上，不用再试
risk: '【已归档】扫码得到的只是 api.qrserver.com 现画的图片，内容是编造的 LPA，手机装不上也没有流量；「分享解锁」不校验、2 秒自动通过；别在这里填个人信息或付款。'
source_url: https://esimnote.com/claim.php
source: eSimNote 官方领取页与内联 JS 实读（2026-11-25：unlockShare 假判定、30 秒假进度条、`// Generate Dummy QR` 与 api.qrserver.com 的假 LPA 串、页面无任何后端接口）+ Ur.io 团队实测无法下载、经其个人助理转达（2026-11-25）
last_verified: '2026-11-25'
verified: false
draft: false
title_en: '[Global] eSimNote free 1GB/10-day eSIM: cannot be installed, the QR code is faked in the browser (avoid)'
value_en: 1GB / 10 days of data (≈$5, not actually obtainable)
highlight_en: 'Archived after testing: on 25 Nov 2026 we read claim.php and its inline JS - "share to unlock" just opens a share window and after two seconds flips to "Share Verified!" with no check, a 30-second progress bar ends in showFinal(), whose comment reads "// Generate Dummy QR", and the QR image is drawn by api.qrserver.com with a made-up "LPA:1$esimnote.com$TRIAL-<timestamp>" payload; the page has no form, fetch or backend at all, so scanning it installs nothing. The detail page stays for reference, with alternatives at the top'
regions_en: '[Global] 12 destinations: US, Europe (33 countries), UK, Germany, France, Spain, Italy, Canada, Australia, Japan, Turkey, Singapore; mainland China is not included (only paid plans on the homepage list China at $2.50/GB)'
conditions_en: 'Archived and unobtainable. Historic terms: an eSIM-capable phone (the page lists iPhone XS-14, Galaxy S20-S23, Pixel 3-7, Huawei P40 and Mate 40); the flow asks you to share the link with one friend before the QR code unlocks; none of the 12 destinations include mainland China.'
risk_en: '[Archived] The QR code is only an image drawn by api.qrserver.com holding a made-up LPA string, so nothing installs and no data arrives; the share-to-unlock step passes automatically in two seconds; do not enter personal details or pay here.'
body_en: 'Archived: the free eSIM cannot be installed. eSimNote''s homepage pushes "Stop Paying Roaming Fees. Start with 1GB Free." and "1,000+ Free Trials Claimed Today", and claim.php offers a $0.00 "1GB Data Pack / 10 Days • 5G Speed" through three steps: pick a destination, share with one friend to unlock, scan the QR code. The 12 destinations are the US, Europe (33 countries), the UK, Germany, France, Spain, Italy, Canada, Australia, Japan, Turkey and Singapore - mainland China is missing. Reading the whole page and its inline JS on 25 November 2026: "unlockShare()" only opens a WhatsApp, Facebook or Messenger share window and after two seconds unconditionally prints "Share Verified!" and unlocks the next step; "startGeneration()" runs a fake 30-second progress bar (Allocating 5G Bandwidth... then Generating Unique ID... then Finalizing...) and its "showFinal()" is commented "// Generate Dummy QR", drawing a QR image from api.qrserver.com whose payload is "LPA:1$esimnote.com$TRIAL-<timestamp>" - an invented activation string, not a carrier profile. There is no form, fetch or backend, no email is sent, and the page still carries three AD SPACE placeholders.'
steps_en:
- Open esimnote.com and press Claim Free 1GB to reach claim.php
- Pick a destination (US, Europe 33, UK, Germany, France, Spain, Italy, Canada, Australia, Japan, Turkey, Singapore) and press Continue
- Share via WhatsApp, Facebook or Messenger, wait two seconds for "Share Verified!", then press Generate QR Code
- The progress bar finishes after 30 seconds and shows a QR code, but it is only a front-end drawing that installs nothing - there is no point retrying
source_en: eSimNote claim page and inline JS read on 25 Nov 2026 (fake share check, 30-second progress bar, `// Generate Dummy QR`, api.qrserver.com payload, no backend) + Ur.io team's test reporting the download fails, relayed by their assistant (25 Nov 2026)
---
【已归档，实测无法下载】eSimNote 首页主打「Stop Paying Roaming Fees. Start with 1GB Free.」与「1,000+ Free Trials Claimed Today」，claim.php 标价 $0.00 的「1GB Data Pack / 10 Days • 5G Speed」，流程是选目的地→分享给 1 位好友解锁→扫二维码，可选 12 个目的地（美国、欧洲 33 国、英国、德法西意、加拿大、澳大利亚、日本、土耳其、新加坡），不含中国大陆。2026-11-25 实读整页 HTML 与内联 JS：「unlockShare()」 只打开 WhatsApp/Facebook/Messenger 分享窗，2 秒后无条件改成「Share Verified!」并解锁下一步；「startGeneration()」 跑 30 秒假进度条（Allocating 5G Bandwidth…→Generating Unique ID…→Finalizing…），结尾 「showFinal()」 的注释直接写着 「// Generate Dummy QR」，二维码由 api.qrserver.com 现场生成，内容为 「LPA:1$esimnote.com$TRIAL-<时间戳>」——编造的激活串，不是运营商下发的 eSIM 配置。页面没有 form、fetch 或任何后端接口，所谓邮件发送也不存在，扫这个码装不上、也不会有流量；claim 页还留着三块 AD SPACE 广告位。官方从未公布结束日期，这条免费试用也从未真正发出过配置，按归档处理，截止日记为 2026-11-24。
