---
title: '[全球]SIMHub：读卡器管理eSIM、打VoWiFi电话收短信，iOS/macOS/Android三端免费自签安装'
url: simhub-esim-reader-vowifi
category: software
link: https://github.com/maow318/simhubforum
domain: simhubkit.com
brand: SIMHub
value: 免费自签（Android版Play售价$2.99）
value_num: 3
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 接上读卡器就能读写可移除eSIM卡里的Profile、开关与下载号码，还能用卡里的号在手机上打VoWiFi电话、收发短信；2026-10-07起iOS版从App Store下架，开发者转在GitHub免费放IPA/APK/macOS包，卡片台账与保号提醒不开读卡器也能用。
regions: '[全球] 线上分发，无地区限制'
kyc_level: none
kyc_note: 无账号无实名，卡资料只存本机；走 GitHub 自签安装
identity_requirement: none
residency_requirement: none
phone_requirement: none
funding_requirement: none
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 读卡器与VoWiFi需自备兼容CCID读卡器（Android需USB OTG）或9eSIM B0/B1蓝牙读卡器，及eSTK/9eSIM/5ber/Xesim等可写eSIM卡，运营商须开通Wi-Fi通话；iOS要17+（旧机只能用SIMKit）；免费Apple ID签名7天过期须重签。
steps:
- 到GitHub的maow318/simhubforum仓库Releases页按平台下载：iOS/iPadOS取SIMHub-29.3.ipa，macOS取SIMHub-macOS-29.22.zip，Android取SIMHub-Android-23.1.apk
- iOS用AltStore、Sideloadly等工具以自己的Apple ID重签IPA后安装，免费Apple ID每7天回来续签一次，数据留在本机
- macOS解压后把SIMHub.app拖进Applications直接打开（已公证）；Android允许安装未知应用后直接装APK，不需重签
- 插上读卡器读EID与Profile列表，扫码或填激活码下载新号码；要用VoWiFi就在Wi-Fi Calling里按运营商选参数，先拿卡里已有的号试一通
risk: 'iOS 版 2026-10-07 起下架，只能自签 IPA；免费 Apple ID 签名 7 天到期，忘续就打不开；Android 不支持紧急呼叫、禁拨 +86；VoWiFi 能否注册取决于运营商。'
source_url: https://play.google.com/store/apps/details?id=cc.forserein.simhub.esim
source: GitHub maow318/simhubforum 与 Releases（2026-11-23实读：388 Stars／90 forks，README标iOS 29.3、macOS 29.22、Android 23.0，Releases最新android-v23.1 2026-10-30，另有SIMKit.ipa与mac-v29.22）+ Google Play cc.forserein.simhub.esim（2026-11-23实读：$2.99、50+下载、更新2026-11-21、无广告、未列内购、发行商SIMKIT LTD）+ iTunes lookup id6759248276 在us/jp/hk/gb/de/sg六区均返回0条（App Store 已无此应用）
last_verified: '2026-11-23'
verified: true
draft: false
title_en: '[Global] SIMHub: manage eSIM cards through a reader and call or text over Wi-Fi Calling, free sideload on iOS, macOS and Android'
value_en: Free (the Android version sells for $2.99)
highlight_en: Manage eSIM profiles through a card reader and call or text over Wi-Fi Calling on iOS, macOS and Android, now free to sideload from GitHub. The iOS build left the App Store on 7 Oct 2026, so the developer posts IPA, APK and macOS packages in its place; the card ledger and expiry reminders work without any reader.
regions_en: '[Global] Distributed online with no regional restriction'
conditions_en: Reader and Wi-Fi Calling features need a compatible CCID reader (USB OTG on Android) or a 9eSIM B0/B1 Bluetooth reader plus a writable eSIM card such as eSTK, 9eSIM, 5ber or Xesim, and the carrier must have Wi-Fi Calling enabled; iOS 17+ is required (older devices must use SIMKit); a free Apple ID signature expires every 7 days and has to be refreshed.
risk_en: 'The iOS build left the App Store on 2026-10-07 and can only be self-signed; a free Apple ID signature expires after 7 days and the app then fails to open; Android has no emergency calling and blocks +86 numbers; VoWiFi depends on the carrier.'
body_en: 'A SIM and eSIM card manager for iOS/iPadOS 17+, macOS 14+ and Android 8+. With a USB CCID reader (USB OTG on Android) or a 9eSIM B0/B1 Bluetooth reader attached, it reads the EID and ICCID, enables, disables, renames and deletes profiles, downloads new ones from a QR code or activation code, and handles pending card notifications; 5ber, Xesim, eSTK, 9eSIM and multi-chip cards such as eSTK.me Max are supported. A card in the reader can place and take calls and send and receive SMS over IKEv2/IPsec and IMS, and a reader or module on a Mac or NAS can be lent to an iPhone over the local network or Tailscale. Pricing: SIMHub X still sells for $2.99 on Google Play with no ads and no in-app purchases listed; the iOS build has been off the App Store since 7 Oct 2026 pending an appeal, and the developer now offers a 29.3 IPA, a 29.22 macOS package and a 23.1 APK free on GitHub.'
steps_en:
- 'Open the Releases page of the maow318/simhubforum repository on GitHub and download the package for your platform: SIMHub-29.3.ipa for iOS/iPadOS, SIMHub-macOS-29.22.zip for macOS, SIMHub-Android-23.1.apk for Android'
- On iOS, re-sign the IPA with your own Apple ID using AltStore, Sideloadly or a similar tool and install it; a free Apple ID needs re-signing every 7 days, and app data stays on the device
- On macOS, unzip it, move SIMHub.app to Applications and open it (it is notarized); on Android, allow installing unknown apps and open the APK, with no re-signing needed
- Attach a reader, read the EID and profile list, then download a new profile by scanning a QR code or entering an activation code; for Wi-Fi Calling pick the carrier profile and test with a number already on the card
source_en: 'GitHub maow318/simhubforum and its Releases (read 2026-11-23: 388 stars, 90 forks; README lists iOS 29.3, macOS 29.22 and Android 23.0, while Releases carry android-v23.1 from 2026-10-30 plus SIMKit.ipa and mac-v29.22) + Google Play cc.forserein.simhub.esim (read 2026-11-23: $2.99, 50+ installs, updated 2026-11-21, no ads, no in-app purchases listed, publisher SIMKIT LTD) + iTunes lookup for id6759248276 returned zero results in the us/jp/hk/gb/de/sg storefronts (the app is no longer on the App Store)'
---
三端SIM/eSIM卡片管理工具，支持iOS/iPadOS 17+、macOS 14+、Android 8+。USB CCID读卡器（Android需OTG）或9eSIM B0/B1蓝牙读卡器接上后，可读EID/ICCID、启用停用删除与下载Profile，兼容5ber、Xesim、eSTK、9eSIM与eSTK.me Max多芯卡；卡里的号还能走IKEv2/IPsec与IMS打VoWiFi电话、收发短信，Mac/NAS上的读卡器可经局域网或Tailscale借给iPhone用。价格：Google Play的SIMHub X仍卖$2.99、无广告、商店未标内购；iOS版2026-10-07起下架申诉中，开发者改在GitHub免费放29.3 IPA、29.22 macOS包与23.1 APK。
