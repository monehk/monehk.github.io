---
title: "eSIM 出国前提前安装会扣天数吗？有效期与手机支持检查"
url: test-esim-before-travel
description: "出发前能验五样：机型装不装得上、装完线路在不在、双卡怎么摆、主号验证码到不到、Wi-Fi Calling 打不打得通；装完是否起算看套餐，流量和热点要落地测。"
category: esim
date: 2026-12-13T18:55
verified: 2026-12-13
draft: false
read_note: "Apple 支持 109317 / 118569 / 123879、Airalo 帮助中心（覆盖区、有效期规则、APN）、Saily 激活帮助页与 APN 说明、Ubigi 安装与激活页，2026-12-13 读取；日费触发条件与 Wi-Fi Calling 国家清单不在此重复，见行前双卡检查那篇。"
related_guides:
  - pre-flight-esim-dual-sim-check
  - free-esim-trials
  - free-test-esim-qr-codes
  - esim-compatible-phones-devices-list
  - why-apps-detect-real-region-on-roaming-esim
title_en: "How to Test an eSIM Before Travel: 5 Checks"
description_en: "Five things a phone lets you check before you fly: the model, the install, the line setup, bank codes and a Wi-Fi call. Data waits for landing."
answer_en: "Five checks finish at home: *#06# for a 32-digit EID, the carrier lock on iPhone, whether your regional model has eSIM at all, whether the travel eSIM installs over Wi-Fi as a second line, and that the home line keeps data roaming off while the travel eSIM carries data. You can also trigger one bank code and place an Airplane-mode-plus-Wi-Fi call to prove Wi-Fi Calling works. Data, hotspot, speed and how apps see you wait for landing; checked 13 December 2026."
read_note_en: "Apple support 109317, 118569 and 123879, Airalo's help centre (coverage, validity policy, APN), Saily's activation and APN articles, and Ubigi's install and activation pages, read 13 Dec 2026; day-pass triggers and Wi-Fi Calling country lists are covered in our pre-flight dual-SIM guide, not repeated here."
body_en: |
  Testing a travel eSIM before you fly goes wrong in one predictable way: people install it, see no data, and decide the plan is broken. Installing is the part you can finish at home; the connection is not. This page goes through what a phone can really verify before departure, what only works after landing, and the order to do it in.

  ## The short answer: five checks you can finish at home

  - **Testable, the hardware**: *#06# for a 32-digit EID, the carrier lock on iPhone, and whether your regional model has an eSIM at all — see Step 1.
  - **Testable, the install**: over Wi-Fi the travel eSIM should appear as a second line you can switch on and choose for data — see Step 2.
  - **Testable, the line setup**: which line carries data, roaming off on the home line, and where the APN and roaming switches live — see Step 3.
  - **Testable, the codes**: make the travel eSIM the data line, then trigger one bank code and watch it reach the home line — see Step 4.
  - **Testable, Wi-Fi Calling**: switch it on, then place a call with Airplane mode plus Wi-Fi; a connected call proves the switch and the account — see Step 5.
  - **Not testable**: data, hotspot, speed, Wi-Fi Calling from abroad and how apps see you. All of that waits for landing.

  ## Step 1: check that this phone can hold an eSIM

  This step costs nothing and takes five minutes, and everything else rests on it: a locked or incompatible phone refuses a perfectly good plan.

  - **Look for an eUICC**: Type \*#06# in the dialler. A 32-digit EID means there is eSIM hardware inside; IMEI and MEID alone mean this phone cannot hold a profile. A few Android builds hide the EID from that code, so the EID line in Settings is the tie-breaker.
  - **iPhone, the lock**: Settings > General > About > Carrier Lock must read No SIM restrictions. A locked phone refuses another carrier's profile even when the EID is there.
  - **Android has no lock screen**: Seeing Add eSIM proves nothing, because locked phones show it too. Ask the carrier, check its own app, or insert another carrier's SIM and see whether it registers.
  - **The regional build decides it**: iPhone 17 and 18 models bought in the US, US Virgin Islands, Canada, Mexico, Japan, Guam and six Gulf states have no SIM tray, and in mainland China only the iPhone 18 Pro, 18 Pro Max, Duo, 17e and Air support eSIM. The model name is not the answer; the market is.
  - **How many lines fit**: iPhone 13 and later run two eSIMs at once, with or without a tray, so a home eSIM plus a travel eSIM is fine. A mainland-China iPhone holds at most two eSIMs, and a deleted mainland eSIM can only be restored at a carrier store.
  - **No tray means no plan B**: iPhone Air, Duo and US iPhone 14 and later have no SIM slot, so if the profile will not install there is no physical-card rescue at the airport.

  ## Step 2: install the travel eSIM and recognise a finished install

  Installing is the only part you can finish completely before departure, so do it while the Wi-Fi is fast and support is awake. Success is not "no error message": it is a line that exists in settings and can be switched on.

  - **Read the validity policy first**: most packages start counting at the first connection, but a rare few start at installation — those begin burning the moment you scan.
  - **Install over a real connection**: installing needs internet, over Wi-Fi or cellular data; Ubigi recommends a stable Wi-Fi network, and Saily adds that an active call blocks the install.
  - **Give it a few minutes**: Airalo says activation can take a few minutes and asks you not to leave the screen, and Saily adds that installation takes up to four minutes and may finish in the background after an error, so look in the SIM settings before retrying — installing the same eSIM twice is what causes the error.
  - **What success looks like**: a second line appears, can be switched on, labelled, and chosen as the data line; with no coverage it reads No Service or Searching, which is the normal resting state rather than a broken profile.
  - **Do not delete it afterwards**: codes are usually single-use. Public Airalo eSIMs generally cannot be reinstalled, Ubigi allows five reinstalls, and Saily's in-app Delete eSIM is permanent, so remove the line in the phone's settings instead.
  - **Phones bought in mainland China**: a non-mainland profile cannot be installed while you are located in the mainland; it installs abroad, with location services on, so make sure there is a working connection at the airport.

  ## Step 3: place both lines, and know where the switches are

  The install only proves the phone accepted a profile. Line placement decides the bill and the signal. iPhone and Android word it differently but you are looking for the same four things: a default data line, roaming off on the home line, roaming on for the travel line, and the APN.

  - **iPhone, choose the data line**: Settings > Cellular > Cellular Data, then pick the travel eSIM. The home line stops carrying data the moment you do.
  - **Home line, Data Roaming off**: Settings > Cellular > the home line > Data Roaming, off. This is the switch that stops data from triggering a day pass.
  - **Travel eSIM, Data Roaming on**: Saily requires roaming on its eSIM and says it adds no charge; Airalo and Ubigi connect through partner networks the same way.
  - **Android, default data SIM**: Settings > Network & internet > SIMs (Pixel) or Connections > SIM manager (Samsung), then set the travel eSIM as the SIM used for mobile data.
  - **Where the APN lives**: iPhone: Settings > Cellular > the travel line > Cellular Data Network. Android: Mobile networks > Access Point Names. New Airalo sets it automatically with globalapn as a fallback, Saily’s APN is wbdata (normally automatic, filled by hand only when data will not connect), and if that page does not exist at all the provider has already pushed the setting.
  - **Turn data switching off for now**: Saily recommends it so the phone cannot fall back to home data; Apple's page and its own footnote disagree about what the switch does (see Caveats).
  - **Label the line on the spot**: call it Travel or Data, because every later step refers to it and a generic eSIM 2 is easy to confuse with the home line.

  ## Step 4: the home number and the bank code, as far as home can check

  Codes are the most valuable item on the list and the easiest to misread: SMS is not data, so moving the data line to the travel eSIM does not disturb incoming texts — but whether a code arrives abroad is only known abroad.

  - **SMS is not data**: receiving a text needs no mobile data and does not touch the travel eSIM's allowance; a data-only plan is not a reason for codes to stop.
  - **Test it the moment the data line moves**: trigger one bank code from the app after switching data to the travel eSIM, and confirm it still lands on the home line. This is what catches a wrongly placed line.
  - **Confirm the number on file**: the bank must have the number on the card you are carrying; change it now if you have moved or cancelled a line.
  - **The half that waits for landing**: abroad the home line must attach to a local network before a text can arrive, and the backup set (authenticator, the bank's push approval, printed recovery codes, a second number) plus the MMS footnote are laid out in our pre-flight dual-SIM guide, so set those up from there.

  ## Step 5: Wi-Fi Calling is one test you can really run at home

  Wi-Fi Calling is one of the few things you can genuinely test before flying: switch it on at home, then place a call with Airplane mode plus Wi-Fi. It solves coverage, not cost, and it has to be enabled before you leave.

  - **Turn it on before departure**: Verizon states that an iPhone must be connected to the Verizon network in the US to activate Wi-Fi Calling, and that it cannot be switched on after you leave; Android phones usually activate over any connection.
  - **How to test it**: Airplane mode on, Wi-Fi on, call a family member or your own second number. If it will not connect, the carrier side is not provisioned yet.
  - **Billing and country limits**: calls to home-country numbers are free, calls to other countries follow each carrier's international plan, and some countries block Wi-Fi Calling outright — the figures, the day-pass triggers and the 13-destination list live in our pre-flight dual-SIM guide, not repeated here.

  ## What cannot be tested: data, hotspot, speed, and how apps see you

  This is where pre-flight searches usually go wrong: a finished install is not a working connection, and the providers say so themselves.

  - **Data**: Airalo states that an eSIM only works inside its coverage area and that installing before you are there will not give you a connection even with every setting done; Saily states plainly that you cannot test its eSIM before you arrive.
  - **A plan that covers your home country starts the clock**: regional and global packages that include where you live connect at home and start counting validity immediately.
  - **Hotspot**: it needs data first, so it is a landing-day test; while you are reading, check that the package allows hotspot at all, because not every provider does.
  - **Speed, 5G and signal**: these come from the partner network on the ground and cannot be judged in advance.
  - **How apps see you**: besides the data IP, the phone still reports the country code inside the SIM, its system language and time zone, and GPS, so banks and streaming apps may still recognise where you are; we cover that separately on this site.
  - **Whether the APN needs a manual entry**: only a real connection shows whether the automatic setup took.

  ## Trying real data at home: count the cost first

  Someone always wants to buy a small package and "just test it". That instinct costs money: a travel plan's value sits in the days after landing, and testing at home may burn its only validity window.

  - **Plans that start at installation**: a minority begin counting the moment the profile is installed, so the test is the usage.
  - **Plans that cover home**: these connect at home and start counting straight away.
  - **A free allowance is the cheaper test**: a 1 GB trial is enough to run the whole setup once and throw away.
  - **To check the phone alone, install one public test profile**: it proves the phone accepts an eSIM, and you delete it afterwards so it does not occupy a slot.
  - **Delete test lines before you fly**: a leftover test line is exactly what gets mixed up with the real plan on landing day.

  ## Landing day, in this order

  When you land, walk through this before reinstalling anything.

  1. **Check three switches**: the travel line is on, it is the data line, and data roaming is on for it.
  2. **Turn Wi-Fi off**: load a page. If data works, everything else is detail.
  3. **If there is no data**: Airplane mode on for ten seconds, then off; restart the phone; check the APN again.
  4. **Test the rest**: try hotspot, then have somebody send an SMS to the home line.
  5. **Then support**: check the plan status and remaining data in the provider's app, and send screenshots of the SIM settings with the message.

  ## FAQ

  - **Can I test the data before I fly?**: No. Travel plans connect only inside their coverage area, which both Airalo and Saily state, and a plan that covers home starts counting the moment you use it.
  - **Is a finished install enough?**: Half of it. It proves the phone accepts the profile; data, hotspot and the APN are only known after landing.
  - **Does installing start the clock?**: Usually not — most packages start at the first connection — but a few start at installation, so read the validity policy of that package first.
  - **Should I switch the home line off?**: Not if you need codes. Keep it on with data roaming off, and avoid answering calls or sending texts on it.
  - **Do codes still arrive after I move the data line?**: Yes. SMS is not data, and the home line still receives normally at home; abroad it depends on the home line attaching to a local network.
  - **Does a test eSIM take up a slot?**: Yes, until you delete it, and a mainland-China iPhone holds two eSIMs at most.

  ## Caveats and open questions

  - **The providers' wording moves**: the Airalo and Saily help pages were read on 13 December 2026; providers change rules without notice.
  - **No Service does not mean a broken install**: with no coverage the line reads No Service as a normal resting state; the real failure is a line that never appears in settings.
  - **Mainland China is still opening up**: Apple's 9 September 2026 page lists five models, three carriers and a store visit; that scope can widen.
  - **Day passes and Wi-Fi Calling country lists are elsewhere**: the US carrier figures live in our pre-flight dual-SIM guide; re-check them if you change carrier.
  - **Menu paths vary by build**: they follow current iPhone, Pixel and Samsung builds, and firmware labels differ by region, so follow the label on the screen.
  - **APN values change**: globalapn and wbdata are those two providers' values today; if they differ, the in-app installation instructions win.

  ## Sources

  - [When can I use my eSIM?](https://www.airalo.com/help/getting-started-with-airalo/E8DFWD88SHUX/when-can-i-use-my-esim/EQOCBMXDPSB2): coverage-area connection, and the two validity triggers.
  - [How do I change my APN settings?](https://www.airalo.com/help/getting-started-with-airalo/E8DFWD88SHUX/how-do-i-change-my-apn-settings/O0V0KFU5QNJM): automatic APN, the globalapn fallback, and the iOS and Android paths.
  - [How to activate your Saily eSIM](https://support.saily.com/hc/en-us/articles/15751572038300-How-to-activate-your-Saily-eSIM-before-and-after-you-travel): the statement that the eSIM cannot be tested before arrival, the wbdata APN, and installing with the line switched off.
  - [Saily: reinstalling your eSIM](https://support.saily.com/hc/en-us/articles/12822203571100-How-to-reinstall-your-Saily-eSIM-on-the-same-or-a-new-phone): installation can take up to four minutes, may finish in the background even if you see an error, and an active call blocks the installation.
  - [Saily: data plan management](https://support.saily.com/hc/en-us/articles/21484628749084-Saily-data-plan-management): the 180-day activation window and automatic activation.
  - [Using Dual SIM with an eSIM](https://support.apple.com/en-us/109317): one data line at a time, Allow Cellular Data Switching, the No Service resting state.
  - [Learn which type SIM your iPhone or iPad uses](https://support.apple.com/en-us/118569): eSIM-only markets, and the mainland and Hong Kong dual nano-SIM models.
  - [Using eSIM with your iPhone in China mainland](https://support.apple.com/en-us/123879): the five models, the rule that non-mainland profiles cannot be installed inside the mainland, and the two-eSIM limit.
  - [Ubigi: installing the eSIM profile](https://cellulardata.ubigi.com/help-center/faq/faq-ubigi-ecommerce/installing-my-esim-profile-with-a-wi-fi-connection/): an internet connection over Wi-Fi or cellular data is required, and a stable Wi-Fi network is recommended.
  - [Ubigi: when does my data plan activate](https://cellulardata.ubigi.com/help-center/faq/esim-data-plan/when-does-my-ubigi-data-plan-activate/): SmartStart, the six-month window, and the immediate start inside coverage.
  - [Verizon Wi-Fi Calling FAQs](https://www.verizon.com/support/wifi-calling-faqs/): the iPhone has to be on the US network to activate Wi-Fi Calling, and it cannot be enabled after leaving.
  - [Get a SIM or eSIM and add it to your Pixel](https://support.google.com/pixelphone/answer/7086887?hl=en): the Pixel path to adding an eSIM.
---
出门前想验一遍旅行 eSIM，最容易白折腾：装上没、机型合不合、双卡摆没摆对，这些十分钟能查完；流量、热点、网速和银行验证码能不能到，只有落地连上当地网络才见分晓。这一页按「能测的测掉、测不了的别硬测」的顺序写，行前照做一遍，落地再按最后一节的顺序开。

## 先说结论：五样能在家验完，其余都得落地

- **能验机型**：\*#06# 看有没有 32 位 EID、运营商锁是不是「无 SIM 卡限制」、国行港版有没有 eSIM 位置——见第一步。
- **能验装机**：旅行 eSIM 用 Wi-Fi 装好后，设置里会多出一条线路，能开关、能选成数据线——见第二步。
- **能验双卡**：哪条线出数据、主号数据漫游关没关、APN 与漫游开关在哪一页——见第三步。
- **能验主号短信**：把数据线换成旅行 eSIM 后，触发一次银行验证码，看它照样落到主号——见第四步。
- **能验 Wi-Fi Calling**：打开它，飞行模式加 Wi-Fi 打一通，通了说明开关和账号都齐——见第五步。
- **验不了的**：流量、热点、网速、境外的 Wi-Fi Calling、App 认不认你，全部要落地才知道——见第六节。

## 第一步：先确认这台手机装得了 eSIM

这一步不花钱、不进套餐，五分钟能查完，但后面所有事都压在它上面：机型不行、锁没解，买多好的套餐都写不进去。

- **看有没有 eUICC**：拨号盘输入 \*#06#，出现 32 位 EID 才算机身里有 eSIM 芯片；只显示 IMEI 或 MEID 的机器装不了。少数安卓机在这个代码里不显示 EID，以设置里那行 EID 为准。
- **iPhone 看锁定**：设置 > 通用 > 关于本机 > 运营商锁定，要写「无 SIM 卡限制」；有锁机就算有 EID，也写不进别家的配置文件。
- **Android 没有锁定页**：能看到「添加 eSIM」证明不了什么，有锁机一样显示；可靠的是问运营商、看运营商 App，或插一张别家的卡看能不能注册。
- **看地区版本**：国行只有 iPhone 18 Pro、18 Pro Max、Duo、17e、Air 五个机型支持 eSIM，其余国行机型没有；港版、澳版部分机型是双 nano-SIM，两张实体卡、没有 eSIM 位置。机型名字不作数，卖到哪才是答案。
- **能装几条线**：iPhone 13 及以后可同时启用两张 eSIM；国行机型最多存 2 个 eSIM，加旅行卡前可能要先删一张，删掉的大陆 eSIM 回国只能去营业厅恢复。
- **没有卡槽就没有退路**：iPhone Air、Duo 与美版 iPhone 14 及以后没有卡槽；这类机器上 eSIM 装不进去，机场没有实体卡方案。

## 第二步：把旅行 eSIM 装上，认出「装成功」的样子

装机是行前唯一能彻底做完的一步，趁 Wi-Fi 稳、客服在线的时候做。标准不是「没报错」，而是设置里真的多出一条能开关的线路。

- **先看有效期规则**：多数套餐首次连网才起算，少数从安装那一刻开始；安装即起算的套餐，扫码就开始倒计时。
- **找个稳的网络装**：安装要联网，Wi-Fi 或蜂窝数据都行，Ubigi 建议用稳定的 Wi-Fi；Saily 另补一条：正在通话会阻断安装。
- **要几分钟，别中途退出**：Airalo 写明激活可能需要几分钟，过程里不要退出界面；Saily 补一句更实用的：安装最长约 4 分钟，报了错也可能已经在后台装完，重试前先回设置里看有没有这条线路——同一个 eSIM 装两次才会出错。
- **装成功的样子**：设置里多出一条线路，能打开、能命名、能被选成数据线；没有覆盖时它显示「无服务」或「正在搜索」，这是正常的休息状态，不是配置文件坏了。
- **装完别删**：激活码与二维码多数只能扫一次。Airalo 公开版一般不能重装、要重新买；Ubigi 同一配置文件最多重装 5 次；Saily 能在 App 里重装，但 App 里的「Delete eSIM」是永久的，要删线去手机设置里删。
- **大陆境内装不了境外卡**：在大陆买的 iPhone，装境外运营商的 eSIM 要在境外、且打开定位服务；所以在机场先确保有 Wi-Fi 可用，别指望落地就能顺手装。

## 第三步：两条线路怎么摆，开关都在哪一页

装机只证明手机肯收配置文件，线路怎么分才是账单和信号的开关。iPhone 和 Android 叫法不同，要找的都是同四样：默认数据线、主号关漫游、旅行线开漫游、APN。

- **iPhone 选数据线**：设置 > 蜂窝网络 > 蜂窝数据，选中旅行 eSIM；选完主号就不再出数据。
- **主号关数据漫游**：设置 > 蜂窝网络 > 主号 > 数据漫游，关。这是拦住「数据触发日费」的那个开关。
- **旅行线开数据漫游**：Saily 明确要求自己的 eSIM 开漫游、并说明不额外收费；Airalo、Ubigi 也是靠这个标记连合作网络。
- **Android 设默认数据 SIM**：设置 > 网络和互联网 > SIM 卡（Pixel）或 连接 > SIM 卡管理器（三星），把旅行 eSIM 设为移动数据用卡。
- **APN 在哪一页**：iPhone 在 设置 > 蜂窝网络 > 旅行线 > 蜂窝数据网络；Android 在 移动网络 > 接入点名称。Airalo 新版自动配置、连不上才填 globalapn，Saily 的 APN 是 wbdata（一般自动，连不上时手填）；设置里根本没有这一页，说明服务商已经推好了。
- **允许蜂窝数据切换先关掉**：Saily 建议关，避免手机回落到主号数据；Apple 那页的说明与脚注对它有出入（见提醒）。
- **当场改名**：把旅行线叫「旅行」或「数据」，后面每一步都要指它，「eSIM 2」很容易和主号搞混。

## 第四步：主号、短信和验证码，在家能验到哪一步

验证码是这份清单里最值钱的一项，也最容易误判：短信不走数据，所以把数据线换成旅行 eSIM 不影响收短信；但「境外收不收得到」只有落地才知道。

- **短信不是数据**：收短信不需要移动数据，也不消耗旅行 eSIM 的流量；纯数据卡不是验证码收不到的理由。
- **数据线一换就验一次**：把旅行 eSIM 设成数据线之后，用银行 App 触发一次验证码，确认它照样落到主号上。这一步抓的是线路摆错。
- **核对预留号码**：银行留的必须是你带出境的那张主卡上的号；换过号、停过卡的，现在就去改。
- **落地才见分晓的那一半**：境外要主号附着上当地网络才收得到短信；备用方案（验证器、银行推送、恢复码、第二号码）和彩信验证码的脚注都写在行前双卡那篇里，照那边配一次。

## 第五步：Wi-Fi Calling 在家就能真打一通

Wi-Fi Calling 是行前少数能真正试出来的东西：在家打开它，飞行模式加 Wi-Fi 拨一个号，通了就说明开关、运营商和账号都齐。它解决的是信号，不是费用，而且必须出发前开好。

- **出发前先打开**：Verizon 写明 iPhone 要在美国连上 Verizon 网络才能开 Wi-Fi Calling，出境后开不了；安卓一般有网就能开。
- **在家这样试**：开飞行模式、连 Wi-Fi、给家人或自己的第二个号码打一通；打不通先查运营商侧有没有开通这项业务。
- **计费与国家限制**：只对本国号码免费，打第三国按各自的国际方案计费，有些国家完全用不了 Wi-Fi Calling；日费触发条件与 AT&T 的 13 国清单都在行前双卡那篇，这里不重复。

## 测不了的：流量、热点、网速、App 认不认你

行前搜索最容易踩空的就是这一块：装机成功不等于数据可用，服务商自己也是这么写的。

- **流量**：Airalo 写明 eSIM 只在指定覆盖区内工作，「出发前装好也不会给你连接，哪怕设置全部做完」；Saily 直接写落地前测不了、套餐只在覆盖的国家或地区连网。
- **覆盖本国的套餐会开表**：区域包、全球包如果含你家所在地，在家一开就连上，有效期当场开始走。
- **热点**：要先有数据，只能落地试；顺手确认这份套餐允不允许热点，不是每家都允许。
- **网速、5G、信号**：由落地当地接的合作网络决定，行前无从判断。
- **App 认不认你**：除了数据线路的 IP，手机还会报 SIM 卡里的国家码、系统语言与时区、GPS 定位，所以银行与流媒体可能照样认得出你在哪，本站另有专篇。
- **APN 要不要手填**：只有真连过一次网，才知道自动配置有没有生效。

## 想在家试一口真流量？先把账算清

总有人想「先买个小套餐试试」，这个念头本身就会花钱：旅行套餐的价值在落地那几天，在家试掉的可能就是它唯一的有效期。

- **安装即起算的套餐**：少数套餐从安装开始计时，装完就开始烧。
- **覆盖本国的套餐**：在家连上就开始烧。
- **免费额度更划算**：一两个 GB 的免费试用最适合拿来把设置跑通一遍，用完就扔，不心疼。
- **只想验「手机肯不肯装」**：用一张公开测试二维码写进配置文件，验完删掉，别占 eSIM 位置（国行最多 2 个）。
- **起飞前清掉测试线**：留着测试用的线路，落地当天最容易和真套餐搞混。

## 落地当天，按这个顺序

落地打开手机，先走这一遍，别急着重装。

1. **看三个开关**：旅行线是开的、被选成数据线、这条线的数据漫游是开的。
2. **关掉 Wi-Fi**：打开一个网页；数据通了，剩下的都是细节。
3. **还是没有数据**：飞行模式开十秒再关，不行就重启，再回头看一次 APN。
4. **按顺序试**：先试热点，再让人发一条短信到主号。
5. **再找客服**：先在服务商 App 里看套餐状态与剩余流量，再把 SIM 设置截图一起发过去。

## 常见问题

- **出发前能不能测流量**：不能。旅行套餐只在覆盖区内连网，Airalo 与 Saily 的官方页都这么写；覆盖本国的套餐一用就开始计时。
- **装机成功算不算准备好了**：只算一半。它只证明手机收得下配置文件，数据、热点和 APN 都要落地才验。
- **在家装了会不会提前开始计时**：多数套餐首次连网才起算，少数安装即起算；买之前看这份套餐的 validity policy。
- **主号要不要关掉**：要收验证码就别关，但要关掉它的数据漫游，并且别在它上面接电话、发短信。
- **换过数据线之后验证码还到吗**：到。短信不走数据，主号在境内照常收；境外能不能到，要看它有没有附着上当地网络。
- **测试 eSIM 会不会占位置**：占，删掉才腾出来；国行机型最多 2 个 eSIM。

## 提醒与待核实

- **各家「能不能测」的口径会变**：Airalo 与 Saily 的帮助页是 2026-12-13 读到的，服务商改规则不通知用户。
- **「无服务」不等于装坏**：没有覆盖时线路显示无服务是正常的休息状态；真正的失败是设置里根本没有出现这条线路。
- **国行 eSIM 的开放范围**：Apple 支持页 2026-09-09 版本列的是 5 个机型、三家运营商、营业厅办理；范围以后可能扩大。
- **日费和 Wi-Fi Calling 的国家清单不在本篇**：美国三大运营商的口径写在行前双卡检查那篇里，换运营商要重新对。
- **菜单路径随系统版本变**：按官方文档与当前 iPhone、Pixel、三星的系统版本写，各家固件叫法不同，按屏幕上的字找。
- **APN 的值会换**：globalapn 与 wbdata 是这两家现在的值，改版后可能不同，以 App 里的安装说明为准。

## 来源与参考

- [When can I use my eSIM?](https://www.airalo.com/help/getting-started-with-airalo/E8DFWD88SHUX/when-can-i-use-my-esim/EQOCBMXDPSB2)：只在覆盖区内连网；有效期两种起算方式。
- [How do I change my APN settings?](https://www.airalo.com/help/getting-started-with-airalo/E8DFWD88SHUX/how-do-i-change-my-apn-settings/O0V0KFU5QNJM)：新版自动配置、globalapn 兜底，以及 iOS 与 Android 的路径。
- [How to activate your Saily eSIM](https://support.saily.com/hc/en-us/articles/15751572038300-How-to-activate-your-Saily-eSIM-before-and-after-you-travel)：落地前测不了、APN 用 wbdata、可以关着线路安装。
- [Saily：重装 eSIM](https://support.saily.com/hc/en-us/articles/12822203571100-How-to-reinstall-your-Saily-eSIM-on-the-same-or-a-new-phone)：安装最长约 4 分钟、报错后可能在后台装完、通话中装不了。
- [Saily：套餐管理](https://support.saily.com/hc/en-us/articles/21484628749084-Saily-data-plan-management)：180 天激活窗与自动激活。
- [Using Dual SIM with an eSIM](https://support.apple.com/en-us/109317)：同一时间只有一条数据线、允许蜂窝数据切换、另一条线的「无服务」状态。
- [Learn which type SIM your iPhone or iPad uses](https://support.apple.com/en-us/118569)：eSIM-only 的 12 个市场，以及国行与港版的双 nano-SIM 机型。
- [Using eSIM with your iPhone in China mainland](https://support.apple.com/en-us/123879)：国行 5 个机型、境外配置文件不能在大陆境内安装、最多两个 eSIM。
- [Ubigi：安装 eSIM 配置文件](https://cellulardata.ubigi.com/help-center/faq/faq-ubigi-ecommerce/installing-my-esim-profile-with-a-wi-fi-connection/)：安装需要联网，Wi-Fi 或蜂窝数据都可以，建议用稳定的 Wi-Fi。
- [Ubigi：套餐什么时候激活](https://cellulardata.ubigi.com/help-center/faq/esim-data-plan/when-does-my-ubigi-data-plan-activate/)：SmartStart、6 个月窗口，以及在覆盖区内购买立即起算。
- [Verizon Wi-Fi Calling FAQ](https://www.verizon.com/support/wifi-calling-faqs/)：iPhone 要在美国网络上开通，出境后无法开启。
- [Get a SIM or eSIM and add it to your Pixel](https://support.google.com/pixelphone/answer/7086887?hl=en)：Pixel 添加 eSIM 的路径。
