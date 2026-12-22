---
title: "eSIM PDP 认证失败怎么办：6 步排查"
url: esim-pdp-authentication-failure
description: "eSIM 有信号却上不了网、报 PDP 认证失败，多半不是码坏了：按数据线路、漫游、APN、套餐状态、重启、找商家 6 步排查，先别再重装。"
category: esim
date: 2026-12-07
verified: 2026-12-07
draft: false
read_note: "3GPP TS 24.008、Android 开发者文档与 Apple、Google、三星官方帮助页，2026-12-07 读取；未写明的标待核实。"
title_en: "eSIM PDP Authentication Failure: Six Things to Check"
description_en: "Travel eSIM with signal but no data and a PDP authentication failure? Check the data line, roaming, APN and plan status before deleting anything."
answer_en: "PDP authentication failure means the phone is on the network but the carrier refused the data session, so neither the QR code nor the installation is usually the problem. Check that mobile data is pointed at the travel eSIM, that data roaming is on for that line and that the APN matches the seller's exactly, then whether the plan is active, out of data or expired; if it still fails, restart, reset network settings and contact the seller. Checked 7 December 2026."
read_note_en: "3GPP TS 24.008, the Android developer docs and Apple, Google and Samsung help pages, read 7 Dec 2026; anything not stated there is marked unverified."
related_guides_en:
  - fix-esim-activation-errors-3-8-timeout
body_en: |
  "PDP authentication failure" usually shows up on a freshly installed travel eSIM: there are signal bars, but nothing loads. PDP stands for Packet Data Protocol context, the data connection a phone sets up with the carrier's network when mobile data is turned on. The error means the phone reached the network, but the network did not accept the data session. Work through the checks below from easiest to hardest.

  ## The short answer: signal, but the data session is refused

  - **What it is**: The phone is on the network, but the carrier refused the data connection. It does not mean the QR code is bad or that the eSIM failed to install.
  - **Check first**: Whether mobile data is set to this eSIM, whether data roaming is on for it, and whether the APN matches what the eSIM seller gave you exactly. See Steps 1 to 3.
  - **Then**: Whether the plan is active, out of data or expired. If it still fails, restart, reset network settings, then contact the eSIM seller. See Steps 4 to 6.

  ## What a PDP authentication failure is, and where it happens

  3GPP TS 24.008 calls the phone's request for a data connection PDP context activation. The network can refuse it with an ACTIVATE PDP CONTEXT REJECT message carrying a cause code.

  These are the cause codes that matter here.

  - **#29 user authentication failed**: The spec says the external packet data network rejected the request because user authentication failed. The on-screen "PDP authentication failure" most likely maps to this, but no maker publishes how cause codes become screen text (unverified).
  - **#27 missing or unknown APN**: The APN is missing or the network does not recognise it. Step three below covers the APN.
  - **#33 requested service option not subscribed**: The requested service is not subscribed. The spec does not say whether an inactive plan triggers this code (unverified).
  - **The same codes in Android**: The Android developer docs list DataFailCause 29 as USER\_AUTHENTICATION, 27 as MISSING\_UNKNOWN\_APN and 33 as SERVICE\_OPTION\_NOT\_SUBSCRIBED, the same numbers as 3GPP.

  ## Step 1: make sure mobile data uses this eSIM

  With two SIMs installed, only one number can use cellular data at a time (Apple's Dual SIM guide). If data is still on your home SIM, the new eSIM will not be used however healthy it is.

  - **iPhone**: Settings > Cellular > Cellular Data, choose this eSIM, and make sure the line is turned on.
  - **Pixel**: Settings > Network & internet > SIMs, set Mobile data to this SIM and make sure Use SIM is on.
  - **Samsung**: Settings > Connections > SIM manager, set this eSIM as the Primary SIM for data and make sure its switch is on.

  ## Step 2: turn on data roaming for this eSIM

  Data roaming lets the phone get online over other networks where the carrier has no coverage. Travel eSIMs often need it on at the destination, and the switch belongs to that eSIM's own settings.

  - **iPhone**: Settings > Cellular, turn on Cellular Data; with two SIMs, tap the number first, then turn on Data Roaming under Cellular Data Options. If the date and time are wrong after you land, Apple says to turn on Set Automatically under General > Date & Time.
  - **Pixel**: Settings > Network & internet > SIMs, pick this SIM and turn on Roaming.
  - **Samsung**: Settings > Connections > Mobile networks, turn on Data Roaming. If it is greyed out, turn on mobile data first.

  > [!WARNING]
  > **Watch for roaming charges**: Turn roaming on for the travel eSIM only. Apple notes that with both lines on, the travel eSIM carries data but your home line may still incur roaming fees.

  ## Step 3: check the APN, including stray spaces and blanks

  The APN (Access Point Name) defines the network path for cellular data. Apple warns that a wrong APN can cost you cellular data and add charges, and that you should not edit it unless your carrier tells you to.

  - **Use only the seller's values**: Copy the eSIM seller's settings exactly and leave other fields alone. On iPhone it is Settings > Cellular > Cellular Data Network; on Pixel, Access point names in the SIM settings.
  - **Stray spaces**: Copy and paste can add a space at either end. No official page covers spaces, but under 3GPP an APN the network does not recognise gets #27, so compare it character by character. This is our troubleshooting advice.
  - **Blank APN**: Some sellers say leave the APN blank, others give a fixed value. Follow the seller; there is no general official rule (unverified).
  - **Undoing changes**: On iPhone, tap Reset Settings on the Cellular Data Network screen to restore the carrier defaults. Updating iOS also resets manual APN changes unless a configuration profile is used, so check again after an update.

  > [!NOTE]
  > **No APN option**: Apple says you can only view or edit the APN if the carrier allows it. If neither location shows it, contact the carrier or eSIM seller.

  ## Step 4: confirm the plan is active, not used up and not expired

  - **Active**: Apple's Dual SIM troubleshooting page says the plan must be set up, ready to use and free of any billing-related block.
  - **Out of data**: Apple notes that going past an international plan's limit can leave you without data or with slower speeds. Usage is on the Cellular screen.
  - **Expiry and when the clock starts**: Some plans start counting on arrival, others at installation, so check the seller's page. Google suggests asking the carrier to confirm nothing has changed with your data plan.

  ## Step 5: restart, then consider a network settings reset

  - **Restart first**: Toggle airplane mode, then restart. Apple's and Google's troubleshooting pages both start here.
  - **iPhone: Reset Network Settings**: Settings > General > Transfer or Reset iPhone > Reset > Reset Network Settings. Apple says this resets all Wi-Fi networks and passwords, cellular settings, and VPN and APN settings.
  - **Pixel**: Settings > System > Reset options > Reset mobile network settings. The separate Reset Bluetooth & Wi-Fi option deletes saved Wi-Fi connections.
  - **Samsung**: Settings > General management > Reset > Reset network settings. Samsung says this resets Wi-Fi, Bluetooth and mobile network settings, so saved Wi-Fi networks need to be joined again.

  > [!WARNING]
  > **Before you reset**: Write down your Wi-Fi passwords, VPN settings and the seller's APN first. You will need to enter them again afterwards.

  ## Step 6: contact the eSIM seller

  If every setting checks out and the error remains, the seller or its partner carrier needs to look at the account and the network side. Apple suggests having this ready.

  - **The exact error**: A screenshot of the message on screen.
  - **IMEI or EID**: On iPhone, Settings > General > About.
  - **Number and account details**: Your phone number and carrier account password or PIN; skip the number for a data-only eSIM.
  - **What you have tried**: Data line, roaming, the APN you entered and whether you reset network settings, so the seller does not have to ask.

  ## FAQ

  - **Does a PDP failure mean the eSIM did not install?**: No. It means the phone reached the network but the operator refused the data session; the profile is installed fine. Do not rush to delete and reinstall.
  - **Which checks fix it most often?**: First confirm mobile data is set to this eSIM, roaming is on for it, and the APN matches the seller's exactly — a stray space is enough to break it. Those three cover most cases.
  - **What if APN and roaming are right and it still fails?**: Confirm the plan is active and not used up or expired, restart, then reset network settings if needed. If it still fails, send the seller the exact error and your EID — they can check the profile on your line.

  ## Caveats and open questions

  - **Screen text and cause codes**: No maker publishes which 3GPP cause code becomes "PDP authentication failure"; this page only says #29 is the likely one.
  - **Blank APN**: Whether a blank APN works depends on the seller and its carrier; unverified.
  - **Menu names**: Pixel and Samsung paths follow their English help pages; names can differ by language and software version.

  ## Related on this site

  If the trouble starts earlier and the eSIM will not download or install, with errors such as Reason Code 3.8 or Read timed out, see the activation errors guide. To check whether the phone itself can download an eSIM, try a public test QR code.

  - [eSIM activation errors: 3.8, timeouts, full eUICC](/en/guides/fix-esim-activation-errors-3-8-timeout/): SGP.22 status codes and what to do for each →
  - [Test eSIM QR codes: check your phone first](/en/guides/free-test-esim-qr-codes/): BetterRoaming and Maya codes, single-phone steps →

  ## Sources

  - [3GPP TS 24.008 (ETSI TS 124 008 V19.5.0)](https://www.etsi.org/deliver/etsi_ts/124000_124099/124008/19.05.00_60/ts_124008v190500p.pdf): Section 6.1.3.1.3 reject causes and Annex I definitions of #27, #29 and #33.
  - [DataFailCause](https://developer.android.com/reference/android/telephony/DataFailCause): Data connection failure constants, including 29, 27 and 33.
  - [Using Dual SIM with an eSIM](https://support.apple.com/zh-cn/109317): One number uses cellular data at a time, and how to change it.
  - [About cellular data roaming options](https://support.apple.com/zh-cn/109037): The roaming switch, date and time, usage limits and roaming fixes.
  - [Use eSIM while traveling internationally](https://support.apple.com/zh-cn/118227): With both lines on, the travel eSIM carries data and the home line may still roam.
  - [View and edit your APN](https://support.apple.com/zh-cn/102483): What the APN does, the cost of a wrong one, resetting it and iOS updates.
  - [Reset network settings](https://support.apple.com/zh-cn/111786): Where the reset is and what it removes.
  - [If you can't set up an eSIM on your iPhone](https://support.apple.com/zh-cn/102478): Airplane mode, the line toggle, restarting, and what to have ready for the carrier.
  - [If Dual SIM with eSIM isn't working](https://support.apple.com/zh-cn/109322): Plans must be set up, ready to use and free of billing blocks.
  - [Connect to mobile networks on a Pixel phone](https://support.google.com/pixelphone/answer/2926415?hl=en): Where Roaming, Access point names and the default data SIM live.
  - [Fix mobile connectivity issues](https://support.google.com/pixelphone/answer/14116080?hl=en): Mobile data checks, the mobile network reset and checking the plan with the carrier.
  - [SIM cards for your Galaxy phone or tablet](https://www.samsung.com/us/support/answer/ANS10001619/): SIM manager and the Primary SIM data setting.
  - [How to turn international data roaming on or off](https://www.samsung.com/uk/support/mobile-devices/how-do-i-turn-international-data-roaming-on-or-off-on-my-samsung-galaxy-device/): Where the Data Roaming switch is and what to do when it is greyed out.
  - [How to troubleshoot mobile data issues](https://www.samsung.com/uk/support/mobile-devices/how-to-troubleshoot-mobile-data-issues): Mobile data checks, a forced restart and the network settings reset.
  - [When there's no network signal on your Galaxy](https://www.samsung.com/sa_en/support/mobile-devices/what-to-do-when-calls-disconnect-or-there-is-no-network-signal-on-your-galaxy-device): A network reset erases saved Wi-Fi, Bluetooth and mobile network settings.
---
「PDP 认证失败」（PDP authentication failure）多见于刚装好的旅行 eSIM：状态栏有信号，网页却打不开。PDP 指 Packet Data Protocol context，是手机打开移动数据时与运营商网络建立的数据连接；报这个错，说明手机已经连上网络，但网络没有接受这次数据会话。下面按从易到难的顺序排查。

## 先说结论：有信号，但数据会话被拒

- **是什么**：手机已连上网络，但运营商网络拒绝了这次数据连接；它不是二维码坏了，也不说明 eSIM 没装上。
- **先查**：蜂窝数据是不是选了这张 eSIM、这张 eSIM 的数据漫游开没开、APN 是否与商家给的完全一致。见「第一至第三步」。
- **再查**：套餐是否已生效、流量是否用完或过期；仍不行再重启、重置网络设置，最后联系 eSIM 商家。见「第四至第六步」。

## eSIM PDP 认证失败是什么：报错发生在哪一步

3GPP TS 24.008 把手机发起数据连接的过程叫作 PDP context activation（PDP 上下文激活）。网络可以回一条 ACTIVATE PDP CONTEXT REJECT 拒绝，并附上原因码。

和本文有关的是下面几条原因码。

- **#29 user authentication failed**：规范的解释是：外部分组数据网络因用户认证失败而拒绝了请求。手机上显示的「PDP 认证失败」很可能对应这一类，但各品牌怎样把原因码翻成屏幕文字，官方没有对照表（待核实）。
- **#27 missing or unknown APN**：APN 缺失或网络不认识，对应下文第三步的 APN 检查。
- **#33 requested service option not subscribed**：所请求的服务没有订阅。套餐未生效时网络是否回这个码，规范没有写（待核实）。
- **Android 里的同名常量**：Android 开发者文档的 DataFailCause 把 29 记为 USER\_AUTHENTICATION、27 记为 MISSING\_UNKNOWN\_APN、33 记为 SERVICE\_OPTION\_NOT\_SUBSCRIBED，编号与 3GPP 一致。

## 第一步：确认蜂窝数据走的是这张 eSIM

手机里装着两张卡时，同一时间只有一个号码能用蜂窝数据（Apple 双卡说明）。数据如果还挂在原来那张卡上，新 eSIM 再正常也用不上。

- **iPhone**：设置 > 蜂窝网络 > 蜂窝数据，选这张 eSIM，并确认这条线路已打开。
- **Pixel**：Settings > Network & internet > SIMs，在 Mobile data 里选这张 SIM，并确认 Use SIM 已打开（菜单名按 Google 英文帮助页，中文系统显示可能不同）。
- **三星**：设置 > 连接 > SIM 管理器，在 Primary SIM 里把用数据的卡设为这张 eSIM，并确认它的开关已打开。

## 第二步：打开这张 eSIM 的数据漫游

数据漫游允许在运营商网络没覆盖的地方经别的网络上网。旅行 eSIM 在目的地常常要打开它，开关在这张卡自己的设置里。

- **iPhone**：设置 > 蜂窝网络，打开蜂窝数据；双卡时先轻点要修改的号码，再进蜂窝数据选项打开数据漫游。抵达后日期时间不对，Apple 建议在通用 > 日期与时间打开自动设置。
- **Pixel**：Settings > Network & internet > SIMs，选这张 SIM 后打开 Roaming。
- **三星**：设置 > 连接 > Mobile networks，打开 Data Roaming；开关是灰的，先确认移动数据已打开。

> [!WARNING]
> **注意漫游费**：只给旅行 eSIM 打开漫游。Apple 提示：两条线路都开着时由旅行 eSIM 走数据，但原来的号码仍可能产生漫游费。

## 第三步：核对 APN（含多余空格和留空）

APN（接入点名称）为蜂窝数据连接定义网络路径。Apple 写明：APN 填错可能失去蜂窝数据连接并产生额外费用，除非运营商要求，不要改 APN。

- **只填商家给的值**：照 eSIM 商家的说明逐字填写，商家没给的字段保持原样。iPhone 在设置 > 蜂窝网络 > 蜂窝数据网络；Pixel 在 SIM 设置里的 Access point names。
- **多余空格**：复制粘贴时首尾容易带上空格。官方页没有专门讲空格；按 3GPP，网络不认识 APN 时会回 #27，所以要逐个字符核对——这一条属排查建议。
- **留空**：有的商家要求 APN 留空、有的要求填固定值，以商家说明为准；官方没有通用规则（待核实）。
- **改坏了怎么恢复**：iPhone 在蜂窝数据网络页轻点还原设置，恢复运营商默认值。更新 iOS 也会还原手动改过的 APN（用配置描述文件的除外），更新后要再检查一遍。

> [!NOTE]
> **看不到 APN 选项**：Apple 说明只有运营商允许时才能查看或编辑 APN；两个位置都没有，就联系运营商或 eSIM 商家。

## 第四步：确认套餐已生效、流量没用完、没过期

- **已生效**：Apple 的双卡排障页要求套餐已设置完毕、可以使用，且没有因账单问题被阻止。
- **流量用完**：Apple 提示：超出国际数据套餐的用量上限，可能耗尽流量或网速变慢；用量在蜂窝网络页面查看。
- **过期与计时规则**：有的套餐到达目的地才开始计时，有的从安装起算，以商家页面为准；Google 建议联系运营商确认数据套餐没有变化。

## 第五步：重启，再考虑重置网络设置

- **先重启**：开关一次飞行模式，再重启手机；Apple 和 Google 的排障页都把这两步放在前面。
- **iPhone 还原网络设置**：设置 > 通用 > 传输或还原 iPhone > 还原 > 还原网络设置。Apple 写明这会还原所有无线局域网和密码、蜂窝网络设置以及 VPN 和 APN 设置。
- **Pixel**：Settings > System > Reset options > Reset mobile network settings；另一项 Reset Bluetooth & Wi-Fi 会删除已保存的 Wi-Fi 连接。
- **三星**：Settings > General management > Reset > Reset network settings；三星说明这会重置 Wi-Fi、蓝牙和移动网络设置，已保存的 Wi-Fi 网络要重新连接。

> [!WARNING]
> **重置前先备好**：先记下常用 Wi-Fi 的密码、VPN 配置和商家给的 APN；重置后这些都要重新填。

## 第六步：联系 eSIM 商家

设置都核对过仍然报错，就需要商家或其合作运营商查账户和网络侧记录。Apple 建议联系前准备好以下信息。

- **报错原文**：截图保存屏幕上的提示文字。
- **IMEI 或 EID**：iPhone 在设置 > 通用 > 关于本机查看。
- **号码与账户信息**：电话号码、运营商账户密码或 PIN；纯数据 eSIM 没有号码可以略过。
- **已做过的排查**：数据线路、漫游、APN 填写的值和是否重置过网络设置，一次说清能少来回几轮。

## 常见问题

- **PDP 认证失败是 eSIM 没装上吗？**：不是。它表示手机已连上网络，但运营商拒绝了这次数据连接；二维码和安装都没问题，别急着重装或删卡。
- **先查哪几项最容易解决？**：先看蜂窝数据是不是选了这张 eSIM、这张卡的数据漫游开没开、APN 是否与商家给的完全一致（多一个空格都不行），三项占大多数。
- **APN、漫游都对还是连不上？**：再确认套餐已生效、流量没用完也没过期，然后重启、必要时重置网络设置；仍不行就带着报错原文和 EID 联系商家，他们能查这张卡在你号码下的状态。

## 提醒与待核实

- **屏幕文字与原因码**：「PDP 认证失败」对应 3GPP 的哪个原因码，各品牌没有公开对照，本文只说「很可能是 #29」。
- **APN 留空**：能否留空取决于商家与其合作运营商，待核实。
- **菜单名**：Pixel 与三星的路径按英文官方页写，中文系统里的显示名可能不同，以手机实际菜单为准。

## 站内相关

如果问题出在更早一步，eSIM 根本下载不下来或装不上，报错里带 Reason Code 3.8、Read timed out 之类，看报错全解那篇；想先确认手机本身能不能下载 eSIM，用公开的测试二维码试一次。

- [eSIM 激活失败报错全解：3.8、超时、空间不足](/guides/fix-esim-activation-errors-3-8-timeout/)：SGP.22 状态码对照与逐条处理 →
- [公开 eSIM 测试二维码：先测手机能不能装](/guides/free-test-esim-qr-codes/)：BetterRoaming 与 Maya 公开码、单机安装办法 →

## 来源与参考

- [3GPP TS 24.008（ETSI TS 124 008 V19.5.0）](https://www.etsi.org/deliver/etsi_ts/124000_124099/124008/19.05.00_60/ts_124008v190500p.pdf)：6.1.3.1.3 PDP 上下文激活被拒的原因码与附录 I 的 #27、#29、#33 释义。
- [DataFailCause](https://developer.android.com/reference/android/telephony/DataFailCause)：数据连接失败原因常量：29、27、33 的取值。
- [通过 eSIM 使用双 SIM 卡功能](https://support.apple.com/zh-cn/109317)：同一时间只有一个号码使用蜂窝数据，以及更改蜂窝数据号码。
- [关于 iPhone 和 iPad 的蜂窝数据漫游选项](https://support.apple.com/zh-cn/109037)：数据漫游开关、日期时间、用量上限与漫游排障。
- [出国旅行时在 iPhone 上使用 eSIM](https://support.apple.com/zh-cn/118227)：两条线路都开时由旅行 eSIM 走数据，原号码仍可能产生漫游费。
- [在 iPhone 和 iPad 上查看和编辑 APN](https://support.apple.com/zh-cn/102483)：APN 的作用、填错的后果、还原设置与 iOS 更新的影响。
- [还原网络设置](https://support.apple.com/zh-cn/111786)：还原网络设置的路径与会被清除的内容。
- [如果你无法在 iPhone 上设置 eSIM](https://support.apple.com/zh-cn/102478)：飞行模式、开关线路、重启，以及联系运营商前要准备的信息。
- [如果 iPhone 上的 eSIM 双 SIM 卡功能无法正常工作](https://support.apple.com/zh-cn/109322)：套餐须设置完毕、可以使用且没有账单问题。
- [Connect to mobile networks on a Pixel phone](https://support.google.com/pixelphone/answer/2926415?hl=en)：Roaming、Access point names 与默认数据 SIM 的设置位置。
- [Fix mobile connectivity issues](https://support.google.com/pixelphone/answer/14116080?hl=en)：移动数据检查、重置移动网络设置与联系运营商核对套餐。
- [SIM cards for your Galaxy phone or tablet](https://www.samsung.com/us/support/answer/ANS10001619/)：SIM 管理器与 Primary SIM 的数据设置。
- [How to turn international data roaming on or off](https://www.samsung.com/uk/support/mobile-devices/how-do-i-turn-international-data-roaming-on-or-off-on-my-samsung-galaxy-device/)：Data Roaming 开关位置与灰色时的处理。
- [How to troubleshoot mobile data issues](https://www.samsung.com/uk/support/mobile-devices/how-to-troubleshoot-mobile-data-issues)：移动数据检查、强制重启与重置网络设置。
- [When there's no network signal on your Galaxy](https://www.samsung.com/sa_en/support/mobile-devices/what-to-do-when-calls-disconnect-or-there-is-no-network-signal-on-your-galaxy-device)：重置网络设置会清除已保存的 Wi-Fi、蓝牙与移动网络配置。
