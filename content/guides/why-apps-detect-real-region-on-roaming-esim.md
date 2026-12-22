---
title: "用了国际漫游卡/海外 eSIM 注册海外 App，为什么风控还能识别真实归属地？"
url: why-apps-detect-real-region-on-roaming-esim
description: "漫游卡换了 IP 归属地，注册 WhatsApp、Oracle Cloud 仍被卡。手机同时在报 SIM 国家码、时区、语言与卡国家，逐层讲清，附 30 秒自检。"
category: esim
date: 2026-12-08
verified: 2026-12-08
draft: false
read_note: "ITU-T E.212、3GPP TS 23.003、Android 与 Apple 开发文档（含 iOS 16.4 Release Notes）、GSMA IR.88、USENIX Security 2025 论文、消基会 2026-10 调查、TikTok 帮助页与隐私政策，2026-12-08 读取；未写明的标待核实。"
related_guides:
  - esim-compatible-phones-devices-list
  - free-esim-trials
  - esim-activation-code-qr-code
title_en: "eSIM Privacy: Why Apps Block Sign-ups & Detect Region"
description_en: "A new eSIM changes one signal. Your phone still reports SIM country, time zone, language, Wi-Fi and card country, which is why some sign-ups get flagged."
answer_en: "A travel eSIM changes the exit IP and nothing else: the phone still reports the card's MCC on Android, the SIM country, language, time zone, location, Wi-Fi scans and the app store and card country, which is why some sign-ups get flagged. The two hardest to hide are the MCC inside the card and the exit IP that roaming hands back to the home operator's country. What helps is knowing what is visible and switching off permissions you never needed to give; checked 8 December 2026."
read_note_en: "ITU-T E.212, 3GPP TS 23.003, Android and Apple developer docs (including the iOS 16.4 release notes), GSMA IR.88, a USENIX Security 2025 paper, Taiwan's CFCT survey of October 2026, TikTok's Help Center and privacy policy, read 8 Dec 2026; anything not stated there is marked unverified."
body_en: |
  You paid more than local data would cost, installed a travel eSIM, and then Oracle Cloud Free Tier replied that it could not verify you. That is not just bad luck. The eSIM changed one signal, the exit IP, while the phone kept reporting a dozen others: the country code inside the SIM, the system language, the time zone, nearby Wi-Fi, the country where the card's home network sits. This page goes through what a phone hands over, and what you can actually control.

  ## The short answer: you changed one IP, the phone reports a set of identities

  - **It is not about a sloppy setup**: A different eSIM, a different exit IP and no location permission still leave several layers in place.
  - **A travel eSIM never sold you a new identity**: It changes the exit IP. The MCC in the card, the language and the time zone stay where they were. You bought data, not another country's identity.
  - **The phone talks by itself**: SIM country code, language, time zone, location, Wi-Fi scan results, app store and card country are all readable.
  - **The two hardest to hide**: On Android, the MCC inside the card (iPhone apps can no longer read it), and the exit IP that roaming hands back to the home network operator's country.
  - **What helps**: Knowing what is visible, and switching off permissions you never needed to give.

  ## Layer by layer: what the phone actually hands over

  Picture a phone holding up a dozen signs at once, and only one of them says where you are.

  - **The card**: MCC and MNC, the country and network the subscription belongs to.
  - **The network**: The exit IP, and the DNS resolver that looked up the domain.
  - **The system**: Language, time zone, device model, even installed fonts.
  - **Location**: GPS when granted, plus cell towers and nearby Wi-Fi access points.
  - **Account and money**: App store country, the country of the payment card, the sign-up phone number.

  None of this is a leak. These are the details systems are built to provide to apps, which is exactly why they are hard to leave behind.

  ## Layer one: the three digits inside the card

  An IMSI is three parts: a three-digit MCC, a two- or three-digit MNC, and the subscriber number (3GPP TS 23.003). The MCC says which country the subscription belongs to.

  Two SIMs is where the joke writes itself: you set the travel eSIM for data, feel untouchable, and the mainland card is still sitting in the other slot with 460 written on it. On Android an app can query any subscription it likes, so which card it reads is its own choice; on iPhone, apps built with the 16.4 SDK or later get no MCC at all.

  - **Common codes**: 460 mainland China, 454 Hong Kong, 440 and 441 Japan, 450 Korea, 234 and 235 the United Kingdom, 310 to 316 the United States, 525 Singapore (ITU list).
  - **An eSIM is the same**: A virtual profile still carries an IMSI, and its home network is read from MCC plus MNC, so a "Japan eSIM" is not necessarily issued in Japan.
  - **Over seventy percent are not local**: In October 2026 Taiwan's CFCT had 172 travel eSIMs measured on Android, reading the home network (HPLMN) from the IMSI; 72.1% were not in the advertised destination, and the Korea and mainland China groups had none. The same survey counts 40.7% by corporate group as belonging to overseas units of China's three state carriers. That is a different question, who runs the card's network, and the two figures are not interchangeable; neither should be quoted alone. This reads the home network, not the exit IP.
  - **Android**: `getSimOperator()` returns the SIM's MCC and MNC; it needs the SIM to be ready and asks for no extra permission.
  - **One exception**: The USENIX paper notes that some travel eSIMs switch IMSI when moving between regions to reach local networks, so on a card that does this the MCC `getSimOperator()` returns is not necessarily fixed.
  - **What stays out of reach**: The IMSI itself (`getSubscriberId()`) has needed a privileged permission since Android 10, so an ordinary app gets the country, not the subscriber identity.
  - **iOS: no reading at all**: Apple's iOS & iPadOS 16.4 Release Notes state that `CTCarrier` returns static values for apps built with the iOS 16.4 SDK or later (76283818). What decides this is the SDK the app was built with, not the OS version on the phone. The value is a placeholder: MCC and MNC 65535, carrierName and isoCountryCode "--", the same on both lines of a dual-SIM phone. Apps built with an older SDK still read a real value.
  - **Dual SIM**: iOS offers carrier information per line, but after the 16.4 SDK both lines return the placeholder values above; Android can query a chosen subscription, and whether an app looks is its own choice.

  > [!NOTE]
  > **A new eSIM is not a new phone**: The profile changes; the other card in the tray and the system settings around it do not.

  ## Layer two: which country the traffic leaves from

  Roaming does not turn into a local network once you land. GSMA's explainer says the visited network carries your data over international transit back to your home network, and the home network connects you to the internet.

  - **Two models**: Home-routed roaming (HRR), where traffic returns to the home gateway, and local breakout (LBO), where it leaves from the visited country.
  - **What HRR produces**: An exit IP where the home network operator sits, not the brand's own country. In the USENIX Security 2025 study of 25 providers, 14 had exit IPs geolocated in the US, where the tests ran; the rest sat in China, Poland, the UK, Denmark and elsewhere, mostly at third-party operators such as Webbing and Transatel.
  - **One example**: That study saw an Irish-brand eSIM exit through a China Mobile address, while a US carrier's eSIM gave a US address, which is where its home network is.
  - **LBO is the rarer one**: The same paper calls local breakout less common among travel eSIM providers, because it needs dedicated partnerships with local operators. Most travel eSIMs are cards issued elsewhere that roam, with traffic returning to the provider's gateway.
  - **A rough test**: If the plan only works with Data Roaming switched on, it most likely uses a roaming architecture rather than a local operator (CFCT's own rule of thumb).
  - **A shared exit**: Mobile networks rely on carrier-grade NAT (the shared block in RFC 6598), so one public address serves many subscribers. A risk engine sees a crowded address, not your home broadband.

  So a "foreign" IP can sit with the home network operator while you stand somewhere else. Two facts, neither of them where you are.

  The product page says "a foreign IP, the world at your fingertips"; what arrives is home routing plus a shared exit: the exit is elsewhere, the identity is not.

  ## Layer three: language, time zone, location and Wi-Fi

  - **Language and time zone**: Apps get both from the system, and TikTok's privacy policy lists time zone settings among the data it collects. A European IP with a UTC+8 clock is a contradiction that needs no permission at all.
  - **Location**: Precise position needs your permission, but cell towers and Wi-Fi access points can also place a device; Google's Geolocation API works from exactly those two inputs.
  - **The Wi-Fi door has closed**: Android needs fine location for scan results, and iOS needs precise location plus an entitlement for the current network's name and BSSID.
  - **The bit that stings**: Turning GPS off feels thorough, and then, on Android, a Wi-Fi scan hands over the routers around you, which is arguably more personal than a city name. iPhone gives third-party apps no scan results at all.

  ## Layer four: money and accounts

  - **The card's country**: Payment APIs give the merchant the country of the card (the country field on a Stripe card object), whatever the IP says.
  - **App store country**: Your Apple Account country or Google Play country is a separate setting with its own rules.
  - **The sign-up number**: The country code of the phone number used at sign-up stays on the account.
  - **Regulated services**: Banks and similar providers check identity documents and the country that issued them under their own rules, which they do not publish in detail.

  ## What happens when the signals disagree

  No platform publishes its rules, so treat the following as familiar situations rather than documented triggers.

  - **WhatsApp**: A verification code that never arrives, or a sign-up called unusual, on a number and a device that disagree about the country.
  - **Facebook**: A new account restricted within minutes and asked for verification.
  - **Oracle Cloud Free Tier**: A sign-up that ends at "unable to verify", after the card and the connection were both changed.
  - **Overseas bank onboarding**: An application paused for a manual review it never explains.
  - **AI subscriptions**: A plan that reports it is not available in your country, while the IP says otherwise.

  The common thread is a mismatch between the device's profile and the account's country, not one single value.

  ## A 30-second check: how transparent you look right now

  Turn off Wi-Fi, use only this eSIM for data, then open these in order. All are free web tools, and their results are for reference only.

  1. cloudflare.com/cdn-cgi/trace: The lightest page. loc= is the country, colo= the data centre that served you.
  2. ipinfo.io/json: Read country, city and org (the ASN) to see which operator the exit belongs to.
  3. dnscheck.tools: See which resolver looked up the domain, and whether it sits in the same country as the IP.

  > [!NOTE]
  > **Disagreeing results are normal**: The exit IP, the resolver and the locale sit on different layers, and any layer left behind makes the profile inconsistent.

  ## Which signals you can control

  Controlling exposure is not the same as disguising it. The goal here is fewer unnecessary signals, not a different country on your profile.

  - **Location permission**: Give precise location only to apps that need it, and check the list now and then.
  - **Wi-Fi scanning**: On Android a scanning switch sits beyond the Wi-Fi toggle; review it with the location permission. On iPhone third-party apps get no nearby scan results, so the location permission is the control.
  - **Account details**: The country on your app store, bank and carrier accounts is worth knowing, because each is checked on its own.
  - **Before buying a card**: Look at the home network, not the product name, and expect data roaming to be required.
  - **What stays out of reach**: The MCC on Android, a home-routed exit, and how a platform weighs any of this.

  ## Buying a travel eSIM without getting burned

  A cheap eSIM is not automatically a scam, but the deals that sound too good usually are. Five things to check before you pay, or scan.

  - **Buy where you can verify it**: The operator's own site or a known platform. Our deal criteria are the same: an official, checkable offer, still live, with the price written plainly.
  - **"Lifetime data" and "unlimited, never expires"**: Almost always fiction. Data costs money; long plans either throttle, or change their terms later.
  - **QR codes from strangers**: An activation code is the credential. Installing someone else's code attaches your device to their plan, so never scan a code you did not buy.
  - **Prices far below the official channel**: Resellers at half price usually recover the difference elsewhere.
  - **Read the code before you install**: Check the operator, the SM-DP+ address and the plan name against the seller's page first.

  - [eSIM activation code to QR code](/en/guides/esim-activation-code-qr-code/): Generate a scannable code from an LPA string in the browser, with nothing uploaded →

  ## Case: why TikTok looks at the SIM card's region

  - **In 2020**: After TikTok left Hong Kong, reporters wrote that it restricted access by SIM card and IP (Fortune, SCMP); the company has never published the rule.
  - **The official line**: TikTok says it estimates approximate location from SIM card region, IP address and device system settings, and keeps estimating with Location Services off. The account region is set at sign-up from the SIM card's region or the IP address, and can be changed later if the conditions are met: you are in that country and active there, you meet its minimum age, any earnings are settled, and the app is the latest version. After one change it may not offer another.
  - **Technical evidence**: A 2024 study of India's app blocks found TikTok calling the SIM country API and sending a country parameter only when an Indian SIM was installed; on dual-SIM phones it read the primary SIM.
  - **What the studies tested**: A Hong Kong SIM in 2020 and an Indian SIM in 2024; none of the material tested a mainland China SIM.
  - **Do not overread it**: TikTok publishes no blocking rule, and the same card can behave differently across accounts and app versions.

  ## FAQ

  - **I switched to a foreign eSIM and still got flagged. Why?**: Because the sign-up sees more than the IP: the SIM's country code, the other SIM in a dual-SIM phone, the system language and time zone, and location where permitted.
  - **Can an app really see the other SIM in my phone?**: Not on iPhone: apps built with the iOS 16.4 SDK or later get the same placeholder values on both lines. On Android the system APIs expose carrier information per subscription, but whether an app uses them is its own choice, and one measurement found apps reading only the primary SIM.
  - **If I turn off GPS, does an app lose my city?**: Not necessarily. Cell towers and Wi-Fi access points can place a device without GPS, if the app holds location permission.
  - **Is a "Japan eSIM" always issued by a Japanese operator?**: No. Most travel eSIMs are issued elsewhere and roam; read the home network rather than the product name.
  - **Can I switch all of this off?**: No. Some of it is part of how mobile networks work. What you can switch off is the permission-based layer, plus the details you choose to put on an account.
  - **Is a travel eSIM useless then?**: Not at all. For data abroad it is convenient and often cheaper. It changes your exit IP, not who the phone says you are; treat the marketing as marketing.

  ## Caveats and open questions

  - **Weighting is unpublished**: No platform says how much each signal counts, so the ordering here is ours.
  - **MCC on iOS**: The 16.4 release notes say `CTCarrier` returns static values for apps built with that SDK or later; the exact placeholders (MCC and MNC 65535, carrierName and isoCountryCode "--") come from developer testing, and both lines of a dual-SIM phone return the same.
  - **Vendor builds**: The no-permission claim for `getSimOperator()` follows the AOSP source; individual manufacturer builds were not tested.
  - **Third-party tools**: The check pages above are independent services, and their readings are indicative, not official.
  - **Rules and law**: Platform terms and local law apply to how a connection is used; presenting a false region can breach them.

  ## Related on this site

  - [2026 eSIM-compatible phones and devices](/en/guides/esim-compatible-phones-devices-list/): Check the model and the region variant before buying →
  - [2026 free eSIM roundup](/en/guides/free-esim-trials/): What each free plan gives, what it costs you and where it works →
  - [eSIM activation code to QR code](/en/guides/esim-activation-code-qr-code/): Turn an LPA string into a scannable code in the browser →
  - [Google AI not available: three region settings](/en/guides/google-ai-region-not-available/): Location, terms country and Play country are separate →

  ## Sources

  - [who.1ms.dog](https://who.1ms.dog/): A page that probes your exit IP, DNS and fingerprints, 136 checks with Shanghai and Tokyo vantage points; a reference link only, not a tool recommendation.
  - [ITU-T E.212 (06/2024)](https://www.itu.int/rec/dologin_pub.asp?id=T-REC-E.212-202406-I%21%21PDF-E&lang=e&type=items): The IMSI, MCC and MNC definitions, and the 90x non-geographic range.
  - [ITU Operational Bulletin 1280, Annex E.212B](https://www.itu.int/dms_pub/itu-t/opb/sp/T-SP-E.212B-2023-PDF-E.pdf): The MNC list, including China Mobile on 460 00.
  - [ITU Operational Bulletin 953, Annex E.212A](https://www.itu.int/dms_pub/itu-t/opb/sp/T-SP-E.212A-2010-PDF-E.pdf): The MCC list, with 460 for China and 454 for Hong Kong.
  - [3GPP TS 23.003 V19.5.0](https://www.etsi.org/deliver/etsi_ts/123000_123099/123003/19.05.00_60/ts_123003v190500p.pdf): Section 2.2, the composition of the IMSI.
  - [TelephonyManager](https://developer.android.com/reference/android/telephony/TelephonyManager): The class reference and its per-subscription method.
  - [AOSP TelephonyManager.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/telephony/java/android/telephony/TelephonyManager.java): getSimOperator() needs no permission; getSubscriberId() requires a privileged one.
  - [Best practices for unique identifiers](https://developer.android.com/training/articles/user-data-ids): Android 10's limits on non-resettable identifiers.
  - [Request permission to access nearby Wi-Fi devices](https://developer.android.com/develop/connectivity/wifi/wifi-permissions): Scan results still need fine location.
  - [iOS & iPadOS 16.4 Release Notes](https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-16_4-release-notes): Core Telephony deprecations: CTCarrier returns static values for apps built with the iOS 16.4 SDK or later (76283818).
  - [serviceSubscriberCellularProviders](https://developer.apple.com/documentation/coretelephony/cttelephonynetworkinfo/servicesubscribercellularproviders): Carrier information per service, deprecated from iOS 16.
  - [CNCopyCurrentNetworkInfo](https://developer.apple.com/documentation/systemconfiguration/cncopycurrentnetworkinfo): Precise location and the Wi-Fi entitlement are required for SSID and BSSID.
  - [Change your Apple Account country or region](https://support.apple.com/en-us/118283): A local payment method and other conditions.
  - [GSMA IR.88 LTE and EPC Roaming Guidelines (v21.0, June 2020)](https://www.gsma.com/newsroom/wp-content/uploads/IR.88-v21.0.pdf): Home-routed and local-breakout architectures; v21.0 is not the current release.
  - [Mobile SMS and Data Roaming Explained (GSMA, 2008)](https://www.gsma.com/about-us/wp-content/uploads/2012/03/smsdataroamingexplained.pdf): Data goes back to the home network, which connects the user to the internet.
  - [eSIMplicity or eSIMplification? (USENIX Security 2025)](https://www.usenix.org/system/files/usenixsecurity25-motallebighomi.pdf): 25 providers measured in the US; Table 1 lists every exit IP, its geolocation and its operator; local breakout is called less common; MaxMind and IPinfo can disagree on one address.
  - [MaxMind: geolocation accuracy](https://support.maxmind.com/knowledge-base/articles/maxmind-geolocation-accuracy): 99.8% at country level, never enough to identify a person.
  - [RFC 6598](https://www.rfc-editor.org/rfc/rfc6598.html): Shared address space for carrier-grade NAT.
  - [Geolocation API overview](https://developers.google.com/maps/documentation/geolocation/overview): Location from cell towers and Wi-Fi access points.
  - [TikTok: Account region](https://www.tiktok.com/support/faq_detail?id=7543896418571033093): The region is set at sign-up from the SIM card's region or IP address, and a later change has conditions.
  - [Location information on TikTok](https://www.tiktok.com/support/faq_detail?id=7543897457726593542): SIM card region, IP and device settings are used even with Location Services off.
  - [TikTok US Privacy Policy](https://www.tiktok.com/legal/page/us/privacy-policy/en): Time zone settings and mobile carrier among the data collected.
  - [Fortune, 13 July 2020](https://fortune.com/2020/07/13/tiktok-ban-workaround/): TikTok restricted Hong Kong users by SIM card and IP (cited as reporting/research).
  - [SCMP/Abacus, 11 July 2020](https://www.scmp.com/abacus/tech/article/3092574/tiktok-has-officially-pulled-out-hong-kong-you-can-still-use-it-if-you): The blocks were based on IP address and SIM card (cited as reporting/research).
  - [Out in the Open: On the Implementation of Mobile App Filtering in India (PAM 2024)](https://www.devashishgosain.com/assets/files/On_app_filtering_in_India_PAM_24_Camera_Ready.pdf): TikTok calls the SIM country API; on dual-SIM phones it reads the primary SIM (cited as reporting/research).
  - [CFCT, 6 October 2026](https://www.consumers.org.tw/product-detail-4144281.html): The official survey: the HPLMN method, 172 samples, and the separate 72.1% (network location) and 40.7% (corporate group) criteria.
  - [CNA, 6 October 2026](https://www.cna.com.tw/news/ahel/202610060203.aspx): The CFCT survey of 172 travel eSIMs and its method.
  - [LTN, 6 October 2026](https://news.ltn.com.tw/news/life/breakingnews/5597401): 27.9% of samples had a home network in the advertised country.
  - [UDN, 6 October 2026](https://udn.com/news/story/7266/9798153): 118 seller pages named a different operator from the lab result.
  - [ETtoday, 6 October 2026](https://www.ettoday.net/news/20261006/3250123.htm): Korea and mainland China had no sample with a local home network.
  - [PTS News, 6 October 2026](https://news.pts.org.tw/article/830140): 40.7% belonged to overseas units of China's three state carriers.
  - [CNA, 28 June 2026](https://www.cna.com.tw/news/ahel/202606280020.aspx): Taiwan's security agency's five precautions for buying eSIMs, from reputable platforms to keeping the QR code private.
  - [Stripe: the Card object](https://docs.stripe.com/api/cards/object): The card's country field.
  - [Cloudflare Trace](https://www.cloudflare.com/cdn-cgi/trace): ip, loc and colo for the current connection.
  - [IPinfo](https://ipinfo.io/json): Country, city and ASN for the current IP.
  - [dnscheck.tools](https://dnscheck.tools/): Which resolvers looked up the request.
---
你花着比本地流量更贵的钱装上旅行 eSIM，注册 Oracle Cloud 免费层，最后收到一句「无法验证你」。扎心的不是这句提示，而是你以为只换了一个 IP。手机其实一直在同时报十几种身份：卡里的国家码、系统语言、时区、身边的 Wi-Fi、归属网络所在的国家。下面逐层看清它交出了什么。

## 先说结论：你换掉的是一个 IP，手机自报的是一串身份

- **不是哪里没设置好**：换了 eSIM、换了出口、关了定位，还有好几层留在原地。
- **漫游卡卖的从来不是新身份**：它改的是出口 IP，卡里的 MCC、系统的语言时区都还在。买的是流量，不是另一个国家的身份。
- **手机自己会说话**：SIM 国家码、语言、时区、位置、Wi-Fi 扫描结果、应用商店与卡国家，都读得到。
- **最难藏的两处**：Android 上卡里的 MCC（iPhone 上的 App 已经读不到），以及漫游把出口交回归属网络运营商所在地这一层。
- **能做的**：知道自己被看到了什么，关掉本来不必给的权限。

## 一层层看：手机到底交出了什么

把一台手机想成同时举着十几块牌子，只有一块写着你在哪。

- **卡**：MCC 与 MNC，订阅归属的国家和网络。
- **网络**：出口 IP，以及查域名的那台 DNS 解析器。
- **系统**：语言、时区、机型，甚至装了哪些字体。
- **位置**：授权后的 GPS，加上基站与身边的 Wi-Fi 热点。
- **账号与钱**：应用商店国家、付款卡国家、注册时的手机号。

这些都不是漏洞，而是系统本来就要提供给 App 的信息，所以也最难甩掉。

## 第一层：卡里的三位国家码

IMSI 分三段：三位 MCC、两到三位 MNC，其余是用户号（3GPP TS 23.003）。MCC 决定这张订阅归属哪个国家。

双卡党最容易在这里破功：数据切给了旅行 eSIM，人觉得天衣无缝，另一卡槽里那张内地卡的 460 还在——Android 上按订阅查得到，读哪一张看 App；iPhone 上 16.4 SDK 之后已经读不到 MCC。

- **常见代码**：460 中国大陆、454 香港、440／441 日本、450 韩国、234／235 英国、310–316 美国、525 新加坡（ITU 名单）。
- **eSIM 也一样**：虚拟卡同样带 IMSI，归属网络看 MCC 加 MNC，所以「日本 eSIM」不一定由日本运营商发行。
- **七成以上不归目的地**：消基会 2026-10 委托电技中心用 Android 实测 172 张旅游 eSIM，从 IMSI 读出的归属网络（HPLMN）有 72.1% 不在商品标示的目的地，韩国组与中国组一张都没有。同一份调查另按「业者集团归属」统计，40.7% 属中国三大电信的境外子公司——这是另一个口径，回答的是「这张卡的网路由谁营运」，与 72.1% 不可互相替代，也不宜单独引用。它读的是归属网络，不是出口 IP。
- **Android**：`getSimOperator()` 返回 SIM 的 MCC 与 MNC，只要求 SIM 就绪，不需要额外权限。
- **一个例外**：USENIX 的论文提到，部分旅行 eSIM 会在跨地区时切换 IMSI 以接入当地网络，所以对这类多 IMSI 的卡，「MCC 一读就定」不一定成立。
- **读不到的那层**：IMSI 本身（`getSubscriberId()`）从 Android 10 起要特权权限，普通 App 拿到的是国家码，不是用户编号。
- **iOS：读不到**：Apple 的《iOS & iPadOS 16.4 Release Notes》写明，用 iOS 16.4 及以后 SDK 编译的 App，`CTCarrier` 一律返回静态值（76283818）。看的是 App 用哪个 SDK 编译，不是你手机的系统版本。实际拿到的是占位值：MCC、MNC 为 65535，carrierName、isoCountryCode 为「--」，双卡两条线路一样。用 16.4 之前 SDK 编译的旧版 App 仍能读到真实值。
- **双卡**：iOS 按每条线路提供运营商信息，但 16.4 SDK 之后两条线路都是上面那组占位值；Android 能按订阅查询，用不用是 App 自己的选择。

> [!NOTE]
> **换一张 eSIM 不等于换一台手机**：卡换了，卡槽里的另一张卡和它周围的系统设置都没换。

## 第二层：流量从哪个国家出海

漫游不是落地就变成本地网络。GSMA 的说明是：拜访网络把数据经国际传输送回你的归属网络，再由归属网络接上互联网。

- **两种架构**：归属地路由（HRR，流量回本国网关）与本地疏导（LBO，从拜访国直接出海）。
- **HRR 的结果**：出口 IP 落在归属网络运营商所在地，不是品牌注册国。USENIX Security 2025 测了 25 家，Table 1 里 14 家的出口 IP 就定位在美国（测试所在地），其余分散在中国、波兰、英国、丹麦等地；多数出口属 Webbing、Transatel 这类第三方运营商。
- **一个例子**：该研究测到某爱尔兰品牌的 eSIM 从中国移动的地址出海；同一批测试里，美国运营商的卡给出的是美国 IP——那是它归属网络本来的位置。
- **LBO 反而少见**：同一篇论文说，本地疏导在旅游 eSIM 里较少见（less common），因为要落地运营商专门合作；多数是外地发行的卡在漫游，出口仍回到供应商的网关。
- **粗判方法**：开通后必须打开「数据漫游」才能上网，多半说明走的是漫游架构（消基会的判断）。
- **共享的出口**：移动网络普遍用运营商级 NAT（RFC 6598 的共享地址段），一个公网 IP 背后是很多用户。风控看到的是「很多人共用的地址」，不是你家宽带。

于是「出口 IP 在境外」可能指的是归属网络运营商所在地，而不是你站的地方。两个事实，都不是你的位置。

宣传页写「海外 IP、畅游全球」，到手的是回传路由加共享出口：出口在别处，身份还在原处。

## 第三层：语言、时区、定位与 Wi-Fi

- **语言与时区**：这两项本来就交给 App，TikTok 的隐私政策把「时区设置」列进自动收集项。IP 在欧洲、时区却是 UTC+8，这种矛盾不用任何权限就能看出来。
- **定位**：精确位置要用户授权，但基站和 Wi-Fi 热点也能算出位置，Google 的地理定位接口用的就是这两样。
- **Wi-Fi 这道门近年关紧了**：Android 取扫描结果要精确位置权限；iOS 取当前 Wi-Fi 名称与 BSSID 要精确定位授权和专门权限。
- **最扎心的一处**：关掉 GPS 觉得万事大吉，Android 上 Wi-Fi 扫描却把周围的路由器交了出去，那比一个城市名更私人（iPhone 不给第三方 App 扫描结果）。

## 第四层：钱和账号

- **卡的国家**：支付接口会把卡的国家交给商户（Stripe 的卡对象里就有 country 字段），和 IP 说什么无关。
- **应用商店国家**：Apple 账号与 Google Play 的国家是两套设置，各有各的规则。
- **注册号码**：注册时用的手机号区号，会留在账号资料里。
- **受监管服务**：银行一类服务按自己的规则核验证件与签发国，细则不公开。

## 信号对不上时，会发生什么

平台不公布判定规则，所以下面这些当场景看，别当触发条件。

- **WhatsApp**：验证码迟迟不来，或注册被提示异常，而号码和设备说的不是同一个国家。
- **Facebook**：新号几分钟内被限制，要求验证。
- **Oracle Cloud 免费层**：卡和出口都换了，最后停在「无法验证」。
- **海外银行开户**：申请被挂起等人工审核，不解释原因。
- **AI 会员**：页面说所在地区不可用，IP 却显示在别处。

共同点是设备画像和账号国家互相矛盾，而不是某一个数值。

## 30 秒自测：此刻你在网站眼里有多透明

先关 Wi-Fi、只用这张 eSIM 的数据，再按顺序打开。都是免费网页工具，结果仅供参考。

1. cloudflare.com/cdn-cgi/trace：最轻的一页，loc= 是国家，colo= 是接你的机房。
2. ipinfo.io/json：看 country、city 和 org（ASN），判断出口属于哪家运营商。
3. dnscheck.tools：看域名是哪个 DNS 解析器查的，和出口 IP 是不是同一个国家。

> [!NOTE]
> **结果对不上是常态**：出口 IP、解析器和语言时区分属不同层，哪一层没跟着变，画像就会矛盾。

## 哪些信号你能控制

控制暴露不等于伪装身份。这里说的是少给一些不必要的信号，不是把资料改成一个别的国家。

- **位置权限**：只给真正需要的 App 精确位置，隔一阵检查一遍清单。
- **Wi-Fi 扫描**：Android 在 Wi-Fi 开关之外还有扫描开关，和定位权限一起看；iPhone 上第三方 App 拿不到周边扫描结果，管住定位权限就够了。
- **账号资料**：商店、银行、运营商账号上的国家值得知道，因为它们各查各的。
- **买卡之前**：看归属网络，而不是商品名字；也要预期要开数据漫游。
- **控制不了的**：Android 上的 MCC、回传的出口，以及平台怎么给这些信号加权。

## 买漫游 eSIM 防骗：便宜得离谱的先停三秒

便宜的 eSIM 不等于骗局，但好得不像真的那些，多半有问题。付钱和扫码之前看五件事。

- **只在能核实的地方买**：运营商官网或知名平台。这和本站收录优惠的标准一样——官方可核验、页面活着、资费写得清。
- **「终身流量」「无限流量永不过期」**：基本是天方夜谭。流量有成本，长期套餐要么限速，要么回头改条款。
- **来路不明的二维码别扫**：激活码就是凭证，装进别人的码，等于把自己的设备绑进别人的套餐。
- **明显低于官方渠道的分销**：大概率有坑，省下的钱常在别处找回来。
- **拿到码先看清内容**：运营商、SM-DP+ 地址、套餐名，和卖家页面逐项对上再装。

- [eSIM 激活码转二维码](/guides/esim-activation-code-qr-code/)：只有 LPA 字符串时，先在浏览器里生成可扫的码，激活码不上传 →

## 案例：TikTok 为什么看 SIM 卡地区

- **2020 年**：TikTok 退出香港后，媒体报道称它按 SIM 卡与 IP 限制访问（Fortune、SCMP），但官方从未公布规则。
- **官方口径**：TikTok 说自己用「SIM 卡地区、IP 地址、设备系统设置」估算大致位置，关掉定位也继续估算；账号地区在注册时按 SIM 卡地区或 IP 确定，之后满足条件可以改——本人在该地区且活跃、年龄达标、已结清收益、App 是最新版，改过一次后可能不再给改。
- **技术侧证据**：2024 年一项印度封禁研究里，TikTok 会调用读 SIM 国家码的接口，只在装了印度 SIM 时把国家参数发给服务器；双卡手机只读主卡。
- **材料范围**：现有材料测的是香港 SIM（2020）与印度 SIM（2024），没有一份实测过内地 SIM。
- **别过度解读**：官方没有公布封锁规则，同一张卡在不同账号、不同版本上表现也可能不同。

## 常见问题

- **换了海外 eSIM，为什么还是被判定异常？**：因为判定看到的不止 IP，还有 SIM 国家码、双卡里的另一张卡、系统语言与时区，以及授权范围内的位置。
- **App 真能看到我双卡里的另一张卡吗？**：iPhone 上读不到——用 iOS 16.4 及以后 SDK 编译的 App，两条线路拿到的都是同一组占位值；Android 的系统接口能按订阅查，但用不用由 App 决定，一项实测里 App 只读了主卡。
- **关掉 GPS，App 就不知道我在哪个城市了吗？**：不一定。只要 App 有定位权限，基站和 Wi-Fi 热点也能大致定位。
- **买「日本 eSIM」就一定是日本运营商发的卡吗？**：不一定。多数旅游 eSIM 由别处发卡再漫游，要看归属网络。
- **这些信息能全部关掉吗？**：不能。有些是移动网络本身的工作方式；能关的是权限那一层，以及你自己填进账号的资料。
- **那漫游 eSIM 是不是没用？**：不是。出国上网它方便也常常更便宜，只是它换的是出口 IP，不是手机自报的身份；宣传当宣传看。

## 提醒与待核实

- **权重不公开**：没有平台说明各项信号占多少，上面的排序是我们的判断。
- **iOS 上的 MCC**：Apple 的《iOS & iPadOS 16.4 Release Notes》（76283818）写明，用 16.4 及以后 SDK 编译的 App，`CTCarrier` 一律返回静态值；具体占位值（MCC、MNC 为 65535，carrierName、isoCountryCode 为「--」）来自开发者实测，双卡两条线路一致。用旧 SDK 编译的 App 仍可读。
- **厂商系统**：`getSimOperator()` 不需权限这一条依据 AOSP 源码，个别厂商的定制系统未逐一实测。
- **第三方工具**：上面那几个检测页都是独立服务，读数仅供参考，不是官方结论。
- **规则与法律**：连接怎么用受平台条款与当地法律约束，伪装地区可能违反条款。

## 站内相关

- [2026 支持 eSIM 的手机与设备清单](/guides/esim-compatible-phones-devices-list/)：按品牌与版本核对，买之前先看这项 →
- [2026 免费 eSIM 盘点](/guides/free-esim-trials/)：逐家写清额度、代价与可用地区 →
- [eSIM 激活码转二维码](/guides/esim-activation-code-qr-code/)：只有 LPA 字符串也能在浏览器里生成可扫的码 →
- [Google AI 地区不可用：三种地区怎么分](/guides/google-ai-region-not-available/)：所在地、服务条款国家与 Play 国家互不联动 →

## 来源与参考

- [who.1ms.dog](https://who.1ms.dog/)：网络出口与指纹检测页，一页给出 136 个探测项，含上海／东京两个视角；只作参考链接，不作工具推荐。
- [ITU-T E.212 (06/2024)](https://www.itu.int/rec/dologin_pub.asp?id=T-REC-E.212-202406-I%21%21PDF-E&lang=e&type=items)：IMSI、MCC、MNC 的定义，以及 90x 非地理码段。
- [ITU 业务通报 1280 附件 E.212B](https://www.itu.int/dms_pub/itu-t/opb/sp/T-SP-E.212B-2023-PDF-E.pdf)：MNC 名单，含中国移动 460 00。
- [ITU 业务通报 953 附件 E.212A](https://www.itu.int/dms_pub/itu-t/opb/sp/T-SP-E.212A-2010-PDF-E.pdf)：MCC 名单，460 为中国、454 为香港。
- [3GPP TS 23.003 V19.5.0](https://www.etsi.org/deliver/etsi_ts/123000_123099/123003/19.05.00_60/ts_123003v190500p.pdf)：2.2 节，IMSI 的组成。
- [TelephonyManager](https://developer.android.com/reference/android/telephony/TelephonyManager)：类参考，以及按订阅调用的方法。
- [AOSP TelephonyManager.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/telephony/java/android/telephony/TelephonyManager.java)：getSimOperator() 无权限要求，getSubscriberId() 要特权权限。
- [Android 唯一标识符最佳实践](https://developer.android.com/training/articles/user-data-ids)：Android 10 对不可重置标识的限制。
- [申请访问附近 Wi-Fi 设备](https://developer.android.com/develop/connectivity/wifi/wifi-permissions)：扫描结果仍需精确位置权限。
- [iOS & iPadOS 16.4 Release Notes](https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-16_4-release-notes)：Core Telephony 弃用说明——用 iOS 16.4 及以后 SDK 编译的 App，CTCarrier 返回静态值（76283818）。
- [serviceSubscriberCellularProviders](https://developer.apple.com/documentation/coretelephony/cttelephonynetworkinfo/servicesubscribercellularproviders)：按每条服务返回运营商信息，iOS 16 起弃用。
- [CNCopyCurrentNetworkInfo](https://developer.apple.com/documentation/systemconfiguration/cncopycurrentnetworkinfo)：取 SSID 与 BSSID 需精确定位授权与 Wi-Fi 权限。
- [更改 Apple 账号国家或地区](https://support.apple.com/en-us/118283)：需要当地付款方式等条件。
- [GSMA IR.88 LTE 与 EPC 漫游指南（v21.0，2020-06）](https://www.gsma.com/newsroom/wp-content/uploads/IR.88-v21.0.pdf)：归属地路由与本地疏导两种架构；v21.0 不是现行版本。
- [SMS 与数据漫游说明（GSMA，2008）](https://www.gsma.com/about-us/wp-content/uploads/2012/03/smsdataroamingexplained.pdf)：数据经国际传输回到本国网络，再由本国网络接上互联网。
- [eSIMplicity or eSIMplification?（USENIX Security 2025）](https://www.usenix.org/system/files/usenixsecurity25-motallebighomi.pdf)：25 家在美国实测，Table 1 逐家列出出口 IP、定位与运营商；本地疏导较少见；同一 IP 在不同库可落在不同国家。
- [MaxMind 地理定位精度](https://support.maxmind.com/knowledge-base/articles/maxmind-geolocation-accuracy)：国家级约 99.8%，但不足以定位到人。
- [RFC 6598](https://www.rfc-editor.org/rfc/rfc6598.html)：运营商级 NAT 的共享地址空间。
- [Geolocation API 概览](https://developers.google.com/maps/documentation/geolocation/overview)：用基站与 Wi-Fi 热点算位置。
- [TikTok：账号地区](https://www.tiktok.com/support/faq_detail?id=7543896418571033093)：注册时按 SIM 卡地区或 IP 确定，之后改地区要满足条件。
- [TikTok 位置信息说明](https://www.tiktok.com/support/faq_detail?id=7543897457726593542)：关掉定位仍用 SIM 卡地区、IP 与设备设置估算。
- [TikTok 美国隐私政策](https://www.tiktok.com/legal/page/us/privacy-policy/en)：把时区设置、移动运营商列为收集的数据。
- [Fortune，2020-07-13](https://fortune.com/2020/07/13/tiktok-ban-workaround/)：TikTok 按 SIM 卡与 IP 限制香港用户（仅作报道/研究引用）。
- [SCMP/Abacus，2020-07-11](https://www.scmp.com/abacus/tech/article/3092574/tiktok-has-officially-pulled-out-hong-kong-you-can-still-use-it-if-you)：限制依据是 IP 地址与 SIM 卡（仅作报道/研究引用）。
- [Out in the Open：印度 App 过滤的实现（PAM 2024）](https://www.devashishgosain.com/assets/files/On_app_filtering_in_India_PAM_24_Camera_Ready.pdf)：TikTok 调用 SIM 国家码接口；双卡只读主卡（仅作报道/研究引用）。
- [消基会，2026-10-06](https://www.consumers.org.tw/product-detail-4144281.html)：172 张旅游 eSIM 的官方调查原文——HPLMN 量测方法，72.1%（网络所在地）与 40.7%（业者集团归属）两个口径。
- [中央社，2026-10-06](https://www.cna.com.tw/news/ahel/202610060203.aspx)：消基会 172 张旅游 eSIM 的调查与方法。
- [自由时报，2026-10-06](https://news.ltn.com.tw/news/life/breakingnews/5597401)：27.9% 的样本归属网络在标示目的地。
- [联合报，2026-10-06](https://udn.com/news/story/7266/9798153)：118 家页面标示的运营商与实测不同。
- [ETtoday，2026-10-06](https://www.ettoday.net/news/20261006/3250123.htm)：韩国与中国大陆样本无一归属当地。
- [公视新闻，2026-10-06](https://news.pts.org.tw/article/830140)：40.7% 属中国三大电信的境外子公司。
- [中央社，2026-06-28](https://www.cna.com.tw/news/ahel/202606280020.aspx)：资安署对购买 eSIM 的 5 项自保建议，从选有商誉平台到不转交二维码。
- [Stripe：Card 对象](https://docs.stripe.com/api/cards/object)：卡对象里的 country 字段。
- [Cloudflare Trace](https://www.cloudflare.com/cdn-cgi/trace)：当前连接的 ip、loc 与 colo。
- [IPinfo](https://ipinfo.io/json)：当前 IP 的国家、城市与 ASN。
- [dnscheck.tools](https://dnscheck.tools/)：哪些解析器查了这次请求。
