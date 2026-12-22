---
title: "eSIM 激活失败报错全解：3.8、超时与空间不足"
url: fix-esim-activation-errors-3-8-timeout
description: "eSIM 下载失败按报错码查：Reason 3.8 是激活码被拒、8.1/4.8 是空间不足、Read timed out 是网络；附 SGP.22 对照与逐条处理。"
category: esim
date: 2026-12-07
verified: 2026-12-07
draft: false
read_note: "GSMA SGP.22 v2.6.1 原文、Oracle Java 文档与 Apple、Google、三星官方帮助页，2026-12-07 读取；未写明的标待核实。"
title_en: "eSIM Activation Errors: 3.8, Timeouts, Full eUICC"
description_en: "Read the eSIM error code first: 3.8 means the activation code was refused, 8.1/4.8 a full eUICC, Read timed out a network issue, each mapped to SGP.22."
answer_en: "Read the code first: \"Read timed out\" or SocketTimeoutException is a network timeout, so switch between Wi-Fi and mobile data and retry rather than reissuing anything. Subject 8.2.6 / Reason 3.8 means the Matching ID in the activation code was refused (check whether it is already installed, then ask the seller to reissue), 8.1 / 4.8 means the eUICC is full and old eSIMs have to go, and an eSIM that installed but shows no signal gets the iPhone airplane-mode, line-toggle, restart and carrier-settings run. Codes mapped to SGP.22 and checked 7 December 2026."
read_note_en: "GSMA SGP.22 v2.6.1, the Oracle Java docs and Apple, Google and Samsung help pages, read 7 Dec 2026; anything not stated there is marked unverified."
body_en: |
  The usual ways an eSIM install fails: Download Failed with java.net.SocketTimeoutException: Read timed out after Confirm Profile in an eSIM manager app; Couldn't activate service on a Pixel with Subject Code 8.2.6 and Reason Code 3.8; or an out-of-space error halfway through. Most of these codes come from the GSMA eSIM specification SGP.22. Look the code up first, then decide whether to retry on another network, delete an old eSIM or ask the seller for a new code.

  ## The short answer: read the code first, then act

  - **Network**: Read timed out / SocketTimeoutException is only a read timeout; switch Wi-Fi or mobile data and retry, the code is not the problem. See Step 2.
  - **Code refused**: Subject 8.2.6 / Reason 3.8 means the Matching ID in the activation code was refused; check whether it is already installed, then re-check the code or ask the seller to reissue. See Step 3.
  - **No room**: 8.1 / 4.8 means the eUICC is out of space; delete expired or unused eSIMs and retry. See Step 4.
  - **Installed but no signal**: on iPhone, work through airplane mode, the line toggle, a restart and carrier settings. See Step 5.

  ## Step 1: look up your code

  Subject Code and Reason Code are SGP.22 status codes: the first names what failed, the second why. Each line gives where it sits in the spec (section and table in v2.6.1); codes we could not find in the text are left out.

  - **8.2.6 / 3.8**: The MatchingID (the AC\_Token or EventID in the activation code) was refused. Check whether the eSIM is already installed; if not, recheck the code, then ask the seller for a new one. Source: SGP.22 v2.6.1, section 5.6.3, table 43.
  - **8.1.1 / 3.8**: The EID does not match the one the SM-DP+ expects, so the code was prepared for another device. Send the seller this phone's EID for a new code. Source: SGP.22 v2.6.1, section 5.6.3, table 43.
  - **8.1 / 4.8**: The eUICC does not have enough space for this profile. Delete expired or unused eSIMs and try again. Source: SGP.22 v2.6.1, section 5.6.3, table 43.
  - **8.1 / 6.1**: The eUICC signature is invalid (table 43 also covers an invalid serverChallenge). Start the download again; if it repeats, give the seller the error and your EID. Source: SGP.22 v2.6.1, section 5.6.2 table 40 and section 5.6.3 table 43.
  - **8.2.7 / 2.2, 3.8, 6.4**: The Confirmation Code is missing, refused, or out of retries. Get the code from the seller; once retries run out, the seller must issue a new order. Source: SGP.22 v2.6.1, section 5.6.2, table 40.
  - **8.8.5 / 4.10, 6.4**: The download order has expired, or its retry limit is used up. Only the seller can issue a new one. Source: SGP.22 v2.6.1, section 5.6.3, table 43.
  - **8.2.1 / 1.2**: The profile is not associated with this EID or is not in the Installed state. Ask the seller to check the profile. Source: SGP.22 v2.6.1, section 5.6.3, table 43.
  - **8.2 / 1.2**: The profile has not yet been released. Wait for the seller to finish the order, or contact them. Source: SGP.22 v2.6.1, section 5.6.3, table 43.
  - **8.8.1 / 3.8**: Invalid SM-DP+ address. If you typed it, check it character by character; if it came from a QR code, ask the seller. Source: SGP.22 v2.6.1, section 5.6.1, table 37.
  - **8.8.4 / 3.7**: The SM-DP+ has no certificate signed by a GSMA CI that this eUICC supports. Nothing on the phone fixes it; the seller has to. Source: SGP.22 v2.6.1, section 5.6.1, table 37.
  - **8.9.1 / 3.8**: Invalid SM-DS address, seen when the phone asks a discovery server for a profile. Contact the seller or carrier. Source: SGP.22 v2.6.1, section 5.8.1, table 48a.
  - **SocketTimeoutException**: Read timed out: a network read took too long. Switch to another Wi-Fi network or to mobile data and retry once the connection is steady. Source: Oracle Java SE docs.

  ## Step 2: Read timed out — retry on another network

  This raw exception usually comes from third-party Android apps that write to an eUICC or a removable eSIM card: after Confirm Profile, the screen turns to Download Failed and shows the Java exception as is.

  - **What it means**: Oracle's Java docs define SocketTimeoutException as a timeout on a socket read or accept. In the GSMA eSIM architecture, the QR code connects the device to the SM-DP+ (the server that prepares and encrypts the profile) and the LPA passes the profile to the eSIM chip. So the app timed out waiting for data from the SM-DP+.
  - **What it is not**: The exception only says a read timed out. It does not say the QR code is invalid or the card is faulty; a refused code has its own status, such as 8.2.6 / 3.8.
  - **What to do**: Try another Wi-Fi network, or switch between Wi-Fi and mobile data, and retry once the connection is steady; Apple says an iPhone must be on Wi-Fi or a hotspot to set up an eSIM. If it keeps timing out, ask the seller to confirm the SM-DP+ address is working.

  ## Step 3: code 8.2.6 / 3.8 — the activation code was refused

  In SGP.22, 8.2.6 is Matching ID and 3.8 is Refused. An activation code reads "1$SM-DP+ address$Matching ID", with "LPA:" in front when it is a QR code, and the SM-DP+ only processes Matching IDs it knows. So the phone reached the server, but the server would not accept the code.

  1. Check whether it is already installed: Settings > Cellular on iPhone, SIM manager on Samsung, Network & internet > SIMs on Pixel. If the line is there, do not scan again.
  2. If you typed the code, check it: the spec allows only upper-case letters, digits and "-" in a Matching ID.
  3. Make sure you have not deleted this eSIM before: Apple says an erased eSIM has to be requested again from the carrier.
  4. If none of that applies, send the seller a screenshot and your EID and ask for a new activation code.

  ## Step 4: a full eUICC — delete unused eSIMs and retry

  - **In the spec**: SGP.22 has two: 8.1 / 4.8 from the server (the eUICC lacks space for this profile) and installFailedDueToInsufficientMemoryForProfile in the installation result (section 2.5.6).
  - **Not quite the same as a count limit**: Samsung says a device can download up to 20 eSIM profiles, but larger profiles leave room for fewer, so chip capacity sets the real number; its Russian site adds 2 to 10 eSIMs depending on the model, with the error "Pamyat zapolnena" (memory full) when space runs out. Apple says an iPhone can hold eight or more eSIMs.
  - **What to do**: Delete expired eSIMs or ones you are sure you no longer need, then retry. Apple warns not to erase an eSIM as a troubleshooting step unless the carrier says so, because you would need a new one; so only remove ones you really are done with.
  - **Samsung phones sold in mainland China**: Samsung China says Galaxy phones bought in mainland China store at most 2 eSIMs, so one must be deleted before adding a travel eSIM.

  ## Step 5: iPhone stuck activating — installed but no signal

  Apple's order: after each step, open Control Center and see whether the carrier appears in the status bar; if not, move to the next step.

  1. Turn Airplane Mode on and off.
  2. Settings > Cellular, find the number you are activating, and turn the line off and on.
  3. Restart the phone.
  4. Settings > General > About, and check the eSIM section for a carrier settings update.
  5. If it still fails, contact the carrier or eSIM seller with the exact error and your IMEI or EID; on iOS 18 or later the Apple Support app can run extra diagnostics.

  ## Other causes: carrier locks, regions and reinstalling

  - **Carrier lock**: On iPhone, Settings > General > About shows Carrier Lock; only "No SIM restrictions" means unlocked, and only the original carrier can unlock it. Apple lists the alert "The SIM card inserted in this iPhone does not appear to be supported". A Pixel bought from a carrier can be SIM-locked for up to 2 years; if "SIM card isn't supported" or "Your service can't be activated" shows after unlocking, Google gives steps to refresh the SIM status. Samsung also sends you back to the original carrier.
  - **Invalid SIM or No SIM**: Apple: confirm the plan is active and the phone is unlocked, restart and check for a carrier settings update; with an eSIM, contact the carrier.
  - **Regional limits**: Apple: an eSIM from a mainland China carrier cannot be used on a device bought outside mainland China, and only some iPhone models support eSIM there. Samsung China: overseas profiles cannot be downloaded in mainland China and vice versa, and installing an overseas eSIM needs location services on.
  - **Reinstalling after deleting**: Apple: after erasing an eSIM, get a new one from the carrier; do not erase one as a troubleshooting step.
  - **Two more Samsung messages**: Samsung's Russian site also lists "Ispolzuetsya na drugom ustroystve" (in use on another device) and "Istek srok deystviya QR-koda" (QR code expired). Its advice: ask the carrier for a new code if the QR or activation code expired, retry later on an unstable network, and reset mobile network settings; if adding failed in a third-party app, turn the eSIM on in Settings > Connections > SIM manager and wait 1 to 2 minutes without restarting. The wording in other languages is unverified.

  ## If the QR code will not scan: enter the SM-DP+ address and code

  - **Split the code first**: The QR content looks like "LPA:1$SM-DP+ address$activation code": the part between the two $ signs is the SM-DP+ address, the last part the activation code (Matching ID).
  - **iPhone**: Settings > Cellular > Add Cellular Plan, tap Enter Details Manually at the bottom, and fill in the SM-DP+ address and activation code; enter the seller's confirmation code if asked.
  - **Samsung**: Settings > Connections > SIM manager > Add eSIM > Scan QR code, then Enter activation code and type the seller's code.
  - **Pixel**: Google's help page goes as far as Settings > Network & internet > SIMs > Add SIM > Set up an eSIM; it does not name the manual entry option (unverified).

  ## How to find your EID

  The EID identifies the eSIM chip. Sellers ask for it when reissuing a code or checking an 8.1.1 / 3.8 error.

  - **iPhone**: Settings > General > About.
  - **Pixel**: Settings > About phone > SIM status, then EID; it is also on the box.
  - **Samsung**: Settings > About phone > Status information, then EID (the path on Samsung's Russian site; names can vary).

  ## FAQ

  - **What does Reason Code 3.8 mean?**: Under Subject Code 8.2.6 it means the MatchingID — the AC\_Token or EventID in the activation code — was refused. Check whether the eSIM is already installed, then re-check the code.
  - **Do I need a new code for Read timed out?**: No, it is a network read timeout. Switch to stable Wi-Fi or mobile data and download again; only suspect the code itself after several failures.
  - **How do I free up eUICC space?**: Delete expired or unused eSIMs and retry; the seller can usually reissue a deleted profile. Be sure the line is truly done with — on iPhone deleting frees the slot but restoring needs a fresh scan.

  ## Caveats and open questions

  - **Screen text**: Pixel's "Couldn't activate service" and "Download Failed" in third-party apps are not on Google's help pages; this page only maps the codes to SGP.22. Whether every code a phone shows comes from the SM-DP+ side is unverified.
  - **Codes left out**: Pixel's Operation Code 9 / Error Code 10014 appears only in community posts and seller help pages, not on Google's own pages, so it is not listed.
  - **The suggested fixes**: SGP.22 defines what codes mean, not what users should do; the first steps above are based on those meanings and the makers' own pages.

  ## Related on this site

  If you have ruled out the network and storage and it still fails, try a public test QR code to tell a phone problem from a code problem. If the eSIM is installed and has signal but shows PDP authentication failure and no data, work through the six checks in the PDP guide.

  - [Test eSIM QR codes: check your phone first](/en/guides/free-test-esim-qr-codes/): BetterRoaming and Maya codes, single-phone steps →
  - [eSIM compatible phones and devices 2026](/en/guides/esim-compatible-phones-devices-list/): Check your model and region first →
  - [eSIM PDP authentication failure: six checks](/en/guides/esim-pdp-authentication-failure/): Signal but no data →

  ## Sources

  - [SGP.22 RSP Technical Specification v2.6.1](https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-22-technical-specification-v2-6-1): Status codes (5.2.6, 5.6.1 table 37, 5.6.2 table 40, 5.6.3 table 43, 5.8.1 table 48a), installation results (2.5.6) and the activation code format (4.1).
  - [A guide to eSIM Architectures](https://www.gsma.com/solutions-and-impact/technologies/esim/wp-content/uploads/2024/08/A-guide-to-eSIM-Architectures.pdf): The roles of SM-DP+, LPA and SM-DS in consumer eSIM, and the QR download flow.
  - [SocketTimeoutException (Java SE 21)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/net/SocketTimeoutException.html): Definition: a timeout on a socket read or accept.
  - [Set up eSIM on iPhone](https://support.apple.com/zh-cn/118669): QR codes, touch and hold, Enter Details Manually, and eight or more eSIMs.
  - [If you can't set up an eSIM on your iPhone](https://support.apple.com/en-us/102478): Airplane mode, the line toggle, restarting, carrier settings and what to have ready.
  - [How to erase an eSIM](https://support.apple.com/zh-cn/102421): Do not erase an eSIM to troubleshoot; a new one must come from the carrier.
  - [How to unlock your iPhone](https://support.apple.com/zh-cn/109316): Where Carrier Lock is shown and the unsupported SIM alert.
  - [If you see Invalid SIM or No SIM](https://support.apple.com/zh-cn/108914): Active plan, unlocking, restarting and the carrier.
  - [Use eSIM while traveling internationally](https://support.apple.com/zh-cn/118227): The unlock requirement and the limit on mainland China carrier eSIMs.
  - [Set up a new eSIM](https://support.google.com/pixelphone/answer/16115470?hl=en): Adding an eSIM from Settings.
  - [Use your Pixel phone with any mobile carrier](https://support.google.com/pixelphone/answer/7107188?hl=en): SIM-lock terms, post-unlock alerts and how to refresh the SIM status.
  - [Find your IMEI and other Pixel phone ID numbers](https://support.google.com/pixelphone/answer/10402530?hl=en): Where to find the EID.
  - [Errors when adding an eSIM (Russian)](https://www.samsung.com/ru/support/mobile-devices/an-error-appears-when-adding-esim-on-samsung-galaxy): Memory full, in use on another device, expired QR code, and where the EID is.
  - [What is the maximum number of eSIM profiles](https://www.samsung.com/ae/support/mobile-devices/what-is-the-maximum-number-of-esim-profiles-for-my-galaxy-device/): Up to 20 profiles, limited in practice by chip memory.
  - [Galaxy eSIM and supported network carriers](https://www.samsung.com/sg/support/mobile-devices/galaxy-esim-and-supported-network-carriers/): Scanning a QR code and entering a code by hand.
  - [Using eSIM on a Galaxy in mainland China](https://www.samsung.com.cn/support/mobile-devices/how-to-use-esim-on-a-samsung-galaxy-device-in-mainland-china/): Two eSIMs at most on mainland models, and where profiles can be downloaded.
  - [Why is my Galaxy phone network locked?](https://www.samsung.com/ae/support/mobile-devices/what-to-do-if-galaxy-phone-has-network-lock-issue/): Why phones are locked and getting an unlock code.
---
装 eSIM 时最常见的几种失败：管理 App 里 Confirm Profile 之后跳出 Download Failed 和 java.net.SocketTimeoutException: Read timed out；Pixel 上显示 Couldn't activate service，附带 Subject Code 8.2.6 和 Reason Code 3.8；还有装到一半提示空间不足。这些码大多来自 GSMA 的 eSIM 规范 SGP.22，先对表找到含义，再决定是换网络重试、删旧 eSIM，还是找商家重发。

## 先说结论：先对码，再动手

- **网络类**：Read timed out / SocketTimeoutException 只是读取超时，换 Wi-Fi 或移动数据重试即可，不是码坏了。见「第二步」。
- **码被拒**：Subject 8.2.6 / Reason 3.8 是激活码里的 Matching ID 被拒；先确认是不是已经装上，再核对码或找商家重发。见「第三步」。
- **装不下**：8.1 / 4.8 是 eUICC 空间不足，删掉过期或不用的 eSIM 再试。见「第四步」。
- **装上了却没信号**：iPhone 按飞行模式、开关线路、重启、查运营商设置的顺序走。见「第五步」。

## 第一步：先对码，找到你遇到的那一条

Subject Code / Reason Code 是 SGP.22 的状态码：前者说明出问题的对象，后者说明原因。下面每条都写了规范原文的出处（v2.6.1 的节号与表号），没有核到原文的码不列。

- **8.2.6 / 3.8**：MatchingID（激活码里的 AC\_Token 或 EventID）被拒。先确认这张 eSIM 是否已经装上；没装就核对激活码，仍不行找商家重发。出处：SGP.22 v2.6.1 第 5.6.3 节表 43。
- **8.1.1 / 3.8**：EID 与 SM-DP+ 预期的不一致，码是给另一台设备准备的。把本机 EID 发给商家重新出码。出处：SGP.22 v2.6.1 第 5.6.3 节表 43。
- **8.1 / 4.8**：eUICC 空间不足，装不下这个配置文件（profile）。删掉过期或不用的 eSIM 后重试。出处：SGP.22 v2.6.1 第 5.6.3 节表 43。
- **8.1 / 6.1**：eUICC 签名无效（表 43 另含 serverChallenge 无效）。重新发起一次下载；仍报错就把报错和 EID 交给商家。出处：SGP.22 v2.6.1 第 5.6.2 节表 40、第 5.6.3 节表 43。
- **8.2.7 / 2.2、3.8、6.4**：确认码（Confirmation Code）缺失、被拒、超过重试次数。向商家要确认码；超过次数要商家重新出码。出处：SGP.22 v2.6.1 第 5.6.2 节表 40。
- **8.8.5 / 4.10、6.4**：下载订单已过期，或下载重试次数超过上限。只能找商家重新下单出码。出处：SGP.22 v2.6.1 第 5.6.3 节表 43。
- **8.2.1 / 1.2**：这个配置文件没有关联到本机 EID，或不在已安装状态。请商家核对配置文件状态。出处：SGP.22 v2.6.1 第 5.6.3 节表 43。
- **8.2 / 1.2**：配置文件尚未释放（has not yet been released）。等商家处理完订单，或直接联系商家。出处：SGP.22 v2.6.1 第 5.6.3 节表 43。
- **8.8.1 / 3.8**：SM-DP+ 地址无效。手动输入时逐字核对地址；扫码出现这个码就找商家确认地址。出处：SGP.22 v2.6.1 第 5.6.1 节表 37。
- **8.8.4 / 3.7**：SM-DP+ 没有本机 eUICC 支持的 GSMA CI 签发的证书，手机设置改不了，要商家处理。出处：SGP.22 v2.6.1 第 5.6.1 节表 37。
- **8.9.1 / 3.8**：SM-DS 地址无效，出现在设备向发现服务器查询配置文件时。联系商家或运营商。出处：SGP.22 v2.6.1 第 5.8.1 节表 48a。
- **SocketTimeoutException**：Read timed out：读取网络数据超时，属于网络问题。换一个 Wi-Fi 或移动数据，网络稳定后重试。出处：Oracle Java SE 文档。

## 第二步：Read timed out — 换网络再下载

这条英文异常常见于 Android 上写 eUICC 或实体 eSIM 卡的第三方管理 App：确认配置文件（Confirm Profile）之后，页面变成 Download Failed，下面直接显示 Java 的原始异常。

- **含义**：Oracle 的 Java 文档对 SocketTimeoutException 的定义是：套接字读取或接受连接时发生了超时。GSMA 的 eSIM 架构里，二维码把设备连到 SM-DP+（准备并加密配置文件的服务器），由 LPA 把配置文件转给 eSIM 芯片；所以这里是 App 连 SM-DP+ 时等数据等超时了。
- **不是什么**：异常本身只说明读取超时，并不说明二维码失效或卡坏了；码被拒时规范另有 8.2.6 / 3.8 这样的状态码。
- **怎么处理**：换一个 Wi-Fi，或从 Wi-Fi 换到移动数据（反过来也行），网络稳定后再试；Apple 写明设置 eSIM 时 iPhone 要连接 Wi-Fi 或热点。反复超时就联系商家，确认 SM-DP+ 地址当前可用。

## 第三步：Code 8.2.6 / 3.8 — 激活码被拒

8\.2.6 在 SGP.22 里是 Matching ID，3.8 是 Refused。激活码的格式是「1$SM-DP+ 地址$Matching ID」，做成二维码时前面加「LPA:」；SM-DP+ 只处理它认得的 Matching ID。也就是说，手机连上了服务器，但服务器不接受这个码。

1. 先看是不是已经装上：iPhone 在设置 > 蜂窝网络，三星在 SIM 管理器，Pixel 在 Network & internet > SIMs。已有这条线路就不用再扫。
2. 手动输入过的话逐字核对：规范规定 Matching ID 只由大写字母、数字和「-」组成。
3. 确认没删过同一张 eSIM：Apple 写明 eSIM 删除后需要联系运营商重新获取。
4. 以上都排除，把报错截图和 EID 发给商家，请对方重发激活码。

## 第四步：eUICC 空间不足 — 删掉不用的 eSIM 再试

- **规范里的码**：SGP.22 有两处：服务器端的 8.1 / 4.8（eUICC 空间不够装这个配置文件），以及安装结果里的 installFailedDueToInsufficientMemoryForProfile（第 2.5.6 节）。
- **和「数量上限」不完全一样**：三星说明：设备最多可下载 20 个 eSIM 配置文件，但单个文件越大能装的越少，实际数量由芯片容量决定；俄罗斯官网另写手机可添加 2 到 10 张 eSIM（视机型），空间不够时提示 «Память заполнена»（存储已满）。Apple 写的是 iPhone 可安装 8 个或更多 eSIM。
- **怎么处理**：删除过期或确定不再用的 eSIM 后重试。Apple 提醒：除非运营商要求，不要把删除 eSIM 当作排障步骤，删掉后要找运营商重新获取；所以只删真的不用的那张。
- **国行三星**：三星中国官网：在中国大陆购买的 Galaxy 最多存储 2 个 eSIM，已满时要先删一个才能装旅行 eSIM。

## 第五步：iPhone 卡在激活 — 装上了却没信号

Apple 的处理顺序是：每做一步就下拉控制中心，看状态栏有没有出现运营商，没有再做下一步。

1. 打开再关闭飞行模式。
2. 设置 > 蜂窝网络，找到要激活的号码，把这条线路关掉再打开。
3. 重启手机。
4. 设置 > 通用 > 关于本机，在 eSIM 一栏看运营商设置有没有更新。
5. 仍不行就联系运营商或 eSIM 商家，带上报错原文和 IMEI 或 EID；iOS 18 及以上还可以用 Apple 支持 App 做额外诊断。

## 其他原因：网络锁、地区限制与删除后重装

- **网络锁**：iPhone 在设置 > 通用 > 关于本机看「运营商锁」，显示「无 SIM 卡限制」才是无锁；只有原运营商能解锁，Apple 列出的提示是 "The SIM card inserted in this iPhone does not appear to be supported"。Pixel 若从运营商购买可能锁卡最长 2 年，解锁后仍报 "SIM card isn't supported" 或 "Your service can't be activated" 时，Google 给出刷新 SIM 状态的步骤。三星同样要找原运营商解锁。
- **Invalid SIM 或 No SIM**：Apple：先确认套餐有效、手机无锁，重启并检查运营商设置更新；装的是 eSIM 就联系运营商。
- **地区限制**：Apple：中国大陆运营商的 eSIM 不能用在大陆以外购买的设备上，大陆只有部分 iPhone 机型支持 eSIM。三星中国：在大陆无法下载境外配置文件，在境外也无法下载大陆配置文件，安装境外 eSIM 需开启位置服务。
- **删除后重装**：Apple：删除 eSIM 后要联系运营商获取新的；不要把删除当作排障步骤。
- **三星的另外两条提示**：三星俄罗斯官网另列出 «Используется на другом устройстве»（已在其他设备上使用）和 «Истек срок действия QR-кода»（二维码已过期）两种提示。它给的办法是：二维码或激活码过期就向运营商要新码，网络不稳定就稍后重试，并可重置移动网络设置；在第三方 App 里添加失败时，到设置 > 连接 > SIM 管理器里打开 eSIM，等 1 到 2 分钟，期间不要重启。其他语言系统的提示原文待核实。

## 扫码失败时：手动输入 SM-DP+ 地址和激活码

- **先拆开激活码**：二维码内容形如「LPA:1$SM-DP+ 地址$激活码」：两个 $ 之间是 SM-DP+ 地址，最后一段是激活码（Matching ID）。
- **iPhone**：设置 > 蜂窝网络 > 添加蜂窝网络套餐，轻点屏幕底部的「手动输入详细信息」，分别填 SM-DP+ 地址和激活码；要求确认码时填商家给的号码。
- **三星**：Settings > Connections > SIM manager > Add eSIM > Scan QR code，再点 Enter activation code，填入商家给的激活码。
- **Pixel**：Google 帮助页写到 Settings > Network & internet > SIMs > Add SIM > Set up an eSIM，没有写手动输入入口的名称（待核实）。

## 如何查看 EID

EID 是 eSIM 芯片的编号。商家重发激活码、或排查 8.1.1 / 3.8 时都会要。

- **iPhone**：设置 > 通用 > 关于本机。
- **Pixel**：Settings > About phone > SIM status，找 EID；包装盒上也有。
- **三星**：Settings > About phone > Status information，找 EID（三星俄罗斯官网的路径，菜单名以实机为准）。

## 常见问题

- **Reason Code 3.8 是什么意思？**：3.8 出现在 Subject Code 8.2.6 下，是 MatchingID（激活码里的 AC\_Token 或 EventID）被拒；先确认这张 eSIM 是否已经装上，没装就核对激活码。
- **Read timed out 要换码吗？**：不用，这是网络读取超时。换一个稳定的 Wi-Fi 或移动数据再下载一次即可；同一张码失败三次以上再怀疑码本身。
- **eUICC 空间不足怎么清？**：删掉过期或不用的 eSIM 再重试，删掉的配置文件通常可以找原商家重发；删之前确认那张卡已经彻底不用，iPhone 删了不占位但恢复要重扫。

## 提醒与待核实

- **屏幕文字**：Pixel 的「Couldn't activate service」和第三方 App 的「Download Failed」不在 Google 帮助页上，这里只按截图里的码对照 SGP.22；手机显示的码是否都来自 SM-DP+ 一侧，待核实。
- **没收的码**：Pixel 的 Operation Code 9 / Error Code 10014 只有社区和商家帮助页提到，Google 官方页没有，本文不列。
- **处理建议**：SGP.22 只定义码的含义，不给用户处理建议；清单里每条前面的第一步是按含义和厂商官方页整理的。

## 站内相关

网络和存储空间都排除了还是装不上，用公开的测试二维码试一次，分清是手机的问题还是码的问题；已经装上、有信号，却提示 PDP 认证失败、连不上数据，按 PDP 那篇的六步排查。

- [公开 eSIM 测试二维码：先测手机能不能装](/guides/free-test-esim-qr-codes/)：BetterRoaming 与 Maya 公开码、单机安装办法 →
- [2026 支持 eSIM 的手机与设备清单](/guides/esim-compatible-phones-devices-list/)：先确认机型与地区版本 →
- [eSIM 提示 PDP 认证失败：6 步排查](/guides/esim-pdp-authentication-failure/)：有信号却连不上数据 →

## 来源与参考

- [SGP.22 RSP Technical Specification v2.6.1](https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-22-technical-specification-v2-6-1)：状态码表（5.2.6、5.6.1 表 37、5.6.2 表 40、5.6.3 表 43、5.8.1 表 48a）、安装结果（2.5.6）与激活码格式（4.1）。
- [A guide to eSIM Architectures](https://www.gsma.com/solutions-and-impact/technologies/esim/wp-content/uploads/2024/08/A-guide-to-eSIM-Architectures.pdf)：消费级 eSIM 架构中 SM-DP+、LPA、SM-DS 的分工与扫码下载流程。
- [SocketTimeoutException (Java SE 21)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/net/SocketTimeoutException.html)：定义：套接字读取或接受连接时发生超时。
- [在 iPhone 上设置 eSIM](https://support.apple.com/zh-cn/118669)：扫码、长按二维码与手动输入详细信息，iPhone 可装 8 个或更多 eSIM。
- [如果你无法在 iPhone 上设置 eSIM](https://support.apple.com/en-us/102478)：飞行模式、开关线路、重启、运营商设置更新与要准备的信息。
- [如何在 iPhone 或 iPad 上抹掉 eSIM](https://support.apple.com/zh-cn/102421)：不要把抹掉 eSIM 当作排障步骤，抹掉后需联系运营商获取新的。
- [如何解锁 iPhone 以便与其他运营商配合使用](https://support.apple.com/zh-cn/109316)：运营商锁的查看位置与 SIM 不受支持的提示原文。
- [如果 iPhone 显示无效 SIM 卡或无 SIM 卡](https://support.apple.com/zh-cn/108914)：有效套餐、无锁、重启与联系运营商。
- [出国旅行时在 iPhone 上使用 eSIM](https://support.apple.com/zh-cn/118227)：无锁要求，以及大陆运营商 eSIM 的设备限制。
- [Set up a new eSIM](https://support.google.com/pixelphone/answer/16115470?hl=en)：从设置添加 eSIM 的路径。
- [Use your Pixel phone with any mobile carrier](https://support.google.com/pixelphone/answer/7107188?hl=en)：锁卡期限、解锁后的报错提示与刷新 SIM 状态的步骤。
- [Find your IMEI and other Pixel phone ID numbers](https://support.google.com/pixelphone/answer/10402530?hl=en)：EID 的查看位置。
- [添加 eSIM 时出现错误怎么办（俄语）](https://www.samsung.com/ru/support/mobile-devices/an-error-appears-when-adding-esim-on-samsung-galaxy)：存储已满、已在其他设备使用、二维码过期三种提示与 EID 位置。
- [What is the maximum number of eSIM profiles](https://www.samsung.com/ae/support/mobile-devices/what-is-the-maximum-number-of-esim-profiles-for-my-galaxy-device/)：最多 20 个配置文件，实际数量受芯片容量限制。
- [Galaxy eSIM and supported network carriers](https://www.samsung.com/sg/support/mobile-devices/galaxy-esim-and-supported-network-carriers/)：扫码与手动输入激活码的路径。
- [如何在中国大陆的三星 Galaxy 手机上使用 eSIM](https://www.samsung.com.cn/support/mobile-devices/how-to-use-esim-on-a-samsung-galaxy-device-in-mainland-china/)：国行最多 2 个 eSIM 与配置文件的下载地区限制。
- [Why is my Galaxy phone network locked?](https://www.samsung.com/ae/support/mobile-devices/what-to-do-if-galaxy-phone-has-network-lock-issue/)：网络锁的原因与向原运营商申请解锁。
