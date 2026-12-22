---
title: "出国 eSIM 双卡怎么设置？原号收验证码、主卡防扣漫游费"
url: pre-flight-esim-dual-sim-check
description: "出发前能做完四件事：主号在目的地能漫游、手机解锁、eSIM 装得上、两条线路摆对；数据、热点和银行验证码要落地才测。附 iPhone 与 Android 逐项设置。"
category: esim
date: 2026-12-13T12:40
verified: 2026-12-13
draft: false
read_note: "Apple 支持 109317（双 SIM 与 eSIM）与 123879（国行 eSIM）、AT&T Wi-Fi Calling 与 International Day Pass 条款、Verizon TravelPass 与 Wi-Fi Calling FAQ、Saily、Airalo、Ubigi 帮助页，以及中国移动、中国联通、中国电信的国际漫游开通与资费页，2026-12-13 读取；官方说法互相矛盾处（Cellular Data Switching）与单家口径在正文标明。"
related_guides:
  - esim-compatible-phones-devices-list
  - free-test-esim-qr-codes
  - free-esim-trials
  - why-apps-detect-real-region-on-roaming-esim
title_en: "Pre-flight eSIM Check: How to Test Dual-SIM & Keep Your Home Number Active"
description_en: "Four checks work before you fly: home line can roam, phone unlocked, eSIM installed, both lines set. Data, hotspot and bank codes only tested on landing."
answer_en: "Six checks work before you fly: the home line can roam, the phone is unlocked (iPhone shows No SIM restrictions under Carrier Lock), the travel eSIM installs over Wi-Fi as a second line, and the travel eSIM is the only line allowed mobile data and the only one with Data Roaming on. Mobile data, hotspot, Wi-Fi Calling over the eSIM and bank codes can only be tested on landing, and a plan that covers your home country starts its clock the moment you switch it on. Checked 13 December 2026."
read_note_en: "Apple support 109317 (Dual SIM with an eSIM) and 123879 (eSIM in China mainland), AT&T's Wi-Fi Calling page and International Day Pass terms, Verizon's TravelPass and Wi-Fi Calling FAQs, the Saily, Airalo and Ubigi help centres, and the China Mobile, China Unicom and China Telecom roaming pages, read 13 Dec 2026; where official pages disagree (Cellular Data Switching) the text says so."
body_en: |
  The fear is not running out of data abroad. It is landing, finding a queue at passport control, and realising your bank's code goes to a number that no longer works, while your home carrier quietly charges a daily roaming fee. And every step below rests on one precondition: the home line must be able to roam in the country you are flying to. With no partner network, or with roaming not activated for your number, not one code can arrive — and only a check before departure settles that. This page is a pre-flight checklist, not a review: what a phone really lets you verify before you fly, what only works after landing, and which of the switches actually decide the bill. Menu paths are for iPhone and Android as of December 2026; the fee figures are the three large US carriers, with the mechanics that apply elsewhere.

  ## The short answer: six checks that work before you fly

  - **Home line roams**: the home line must reach a network in the destination with roaming on, and with data roaming kept off; see Step 0.
  - **Unlocked**: On iPhone, Settings > General > About > Carrier Lock must read No SIM restrictions. Android has no page that states this, so ask the carrier or try another carrier's SIM.
  - **Installs**: The travel eSIM should install over Wi-Fi at home (in mainland China, only after you leave) and appear as a second line. Seeing Add eSIM on Android does not prove the phone is unlocked.
  - **Lines set**: The travel eSIM is the only line allowed to use mobile data and the only line with Data Roaming on; the home line has Data Roaming off.
  - **Not testable at home**: Mobile data, hotspot, Wi-Fi Calling over the eSIM and delivery of bank codes. A plan that covers your home country starts its clock the moment you switch it on.
  - **The one switch that matters**: Data Roaming off on the home line. It stops data from triggering a day pass; it does not stop voice or SMS roaming charges.

  ## Step 0: make sure the home line can roam where you are going

  This comes before the unlock and the install. The home line is the one kept for codes, and if it cannot reach a network in the destination, everything that follows is pointless: no signal means no SMS, and you find that out abroad, where the fix is a call to a carrier you cannot easily make without a working line — and a card that does not support roaming cannot be fixed even by them. Settle two things at home: the carrier has a roaming partner in that country, and roaming is activated for your number.

  - **Check coverage and the local partner network**: every carrier's roaming page lists the networks it uses by destination; if the country is missing, you land with no signal, and if only some networks are listed it depends on which one your phone picks. Hong Kong's csl, SmarTone, 3HK and China Mobile Hong Kong, and AT&T, Verizon and T-Mobile in the US, all list roaming destinations on their own sites; prepaid cards and MVNOs vary, so check their own coverage page.
  - **Mainland China: activate roaming before you fly**: China Mobile's International/China-Hong Kong-Macau-Taiwan roaming is one feature that covers the SARs and costs nothing to add, by text, on its site, through 10086 or at a store (the national page's example is GMKT to 10086, while Beijing Mobile's own page uses KTGM, so keywords are not uniform); China Unicom requires the international roaming permission, and its page tells users who lack it to bring ID and a deposit to a store before anything can be ordered; China Telecom's roaming FAQ says a postpaid New Tianyi International card can be activated in the roaming section or at a store, and that voice roaming can be taken without data, while prepaid cards follow their own rules. This is the carrier-side feature, not the Data Roaming switch on the phone.
  - **Roaming for SMS only**: the home line has to stay registered to receive codes, but keep Data Roaming off on it and never choose it as the data line. Incoming plain texts are normally free — China Mobile's VoLTE roaming rate table lists incoming SMS as free and China Telecom's rate page says the same — while outgoing texts and calls are billed as usual; check your own carrier.
  - **Do not leave this to landing day**: if you only find out abroad, the hotlines still work from overseas — China Mobile +86 138 0010 0186 (free from a China Mobile number) and China Telecom +86 189 1891 0000 — but whether the number can be activated at all depends on the card and its status, so do it at home while you can.

  ## Step 1: confirm the phone is unlocked and can hold an eSIM

  An eSIM profile is written into the phone's eUICC; a carrier lock refuses profiles from other carriers even when the hardware is there. This is the first thing to settle, because nothing later works without it.

  - **iPhone, the lock**: Settings > General > About > Carrier Lock. It must read No SIM restrictions. Some regional builds name the Cellular menu Mobile Data or Mobile Service; the Carrier Lock line is in About either way.
  - **Pixel**: Settings > Network & internet > SIMs > Add SIM > Set up an eSIM. An installed profile appears in the same SIMs list.
  - **Samsung**: Settings > Connections > SIM manager > Add eSIM. Older builds call it SIM card manager.
  - **Android and the lock**: There is no Android-wide screen that shows the lock state, and Add eSIM being visible proves nothing; a locked phone shows it too. Check the carrier's own app, ask the carrier, or insert another carrier's SIM and see whether it registers. A public test eSIM is the cheapest way to find out whether the phone accepts a profile at all.
  - **The EID**: Type *#06# in the dialler. A 32-digit EID means there is an eUICC inside; an IMEI alone means this phone cannot hold an eSIM.
  - **No tray to fall back on**: iPhone Air and iPhone Duo, US iPhone 14 and later, and eSIM-only regional variants have no SIM slot. If the eSIM will not install on one of those, there is no physical-card plan B at the airport.

  ## Step 2: install the travel eSIM once, at home

  Installing is the part you can finish before departure, and it is worth doing while support is awake and your Wi-Fi is fast. Treat the profile as something you install once and keep.

  - **Install over a real connection**: Installing needs an internet connection, over Wi-Fi or cellular data; Ubigi recommends a stable Wi-Fi network, and Saily adds that an active phone call blocks installation.
  - **Do not delete it afterwards**: Activation codes and QR codes are usually single-use. Airalo says public-app eSIMs typically cannot be reinstalled and a new purchase is needed, though the new app lets you set the device up again without a limit; Ubigi allows up to five reinstalls of the same profile; Saily reinstalls from the app under the same login, but warns that Delete eSIM inside the app is permanent, so remove the line in the phone's settings instead.
  - **In mainland China, install after you leave**: For an iPhone bought in mainland China, Apple requires location services to be on and states that an eSIM from a carrier outside the mainland cannot be installed while you are located there. Such a phone holds at most two eSIMs, so you may need to remove one, and a removed mainland eSIM can only be restored at a carrier store.
  - **Read the validity policy first**: A few plans start counting from installation rather than from the first connection, so check the package details before you scan anything.
  - **Label the line**: Call it Travel or Data on the spot. Every later step refers to it, and a generic eSIM 2 is easy to mix up with the home line.

  ## Step 3 on iPhone: which line does what

  iOS runs one data line at a time. There is no per-line switch that turns data off for the home line; you choose the line that carries data, then defend it with roaming settings.

  - **Data line**: Settings > Cellular > Cellular Data, then pick the travel eSIM. The home line stops carrying data as soon as you do this.
  - **Home line, Data Roaming off**: Settings > Cellular > the home line > Data Roaming, off. This is the switch that stops a day pass from data.
  - **Travel eSIM, Data Roaming on**: Saily explicitly requires data roaming on its eSIM and says it adds no charge; Ubigi and Airalo connect the same way. Leave it on for the travel line.
  - **Allow Cellular Data Switching**: Saily advises turning it off so the phone cannot fall back to home data. Apple's page says the other line can only borrow this line's data for Wi-Fi Calling when it is on, and a footnote adds that the switching does not work while the data line is roaming. A travel eSIM abroad is roaming anyway, so by that footnote the switch would not help there; keep it off for the trip and let Wi-Fi Calling work over real Wi-Fi.
  - **Keep the home line on or off**: On, if you need SMS and bank codes; the line has to be registered on a network abroad to receive them. Off, if you want to be sure no call or text can be charged: that also stops incoming codes.
  - **What Data Roaming off does not cover**: Voice calls and SMS still roam and are still billed per your carrier's roaming rules. Data roaming off is a data guard, not a free pass.
  - **The Apple footnote worth knowing**: If data roaming is on for the line that uses cellular data, the voice-only line loses Visual Voicemail and MMS. A bank that sends codes as picture messages will look broken.

  ## Step 4 on Android: the four settings that matter

  Android is simpler but the names differ by maker. What you are looking for is one default data SIM, roaming off on the home SIM, roaming on for the travel eSIM, and nothing set to switch between them.

  - **Default data SIM**: Settings > Network & internet > SIMs (Pixel) or Connections > SIM manager (Samsung), then set the travel eSIM as the SIM used for mobile data.
  - **Home SIM roaming off**: In the same SIM manager, open the home SIM and turn Data roaming off. On phones where roaming is one switch for the whole device rather than one per SIM, Airalo's help centre says Android roaming usually applies to all SIMs in use, so turn the home SIM off entirely instead.
  - **Travel eSIM roaming on**: Turn roaming on for the eSIM; travel providers route through partner networks and expect the flag to be set.
  - **No data switching**: Android has no Allow Cellular Data Switching line. If a setting offers to switch SIMs or networks for better data, turn it off, and check after a restart that the default data SIM did not move back.

  ## Why these settings matter: what triggers a roaming day pass

  A day pass is not a subscription you can forget about; it starts when the phone uses the home line abroad. The definitions below are from the carriers' own pages and decide whether an incoming bank code costs you a day.

  - **Verizon TravelPass**: 12 USD a day, 6 USD in Mexico and Canada. It starts when you make or answer a call, send a text or use data in a TravelPass country; received texts are not on that list.
  - **AT&T International Day Pass**: 12 USD a day, and 6 USD for each additional line used on the same day; there is no daily fee in Mexico and Canada if your domestic plan includes them. It starts on the first data use, a call made or answered, or a sent text, and AT&T adds it automatically if you use the phone abroad without another international feature; received texts are rated as domestic and do not trigger it. Its terms also tell customers who do not want the fee to turn off cellular data roaming and Wi-Fi Calling.
  - **T-Mobile**: Most plans already include unlimited texting and slow data abroad in more than 200 destinations, so there is no silent day fee to dodge; check your plan before buying anything.
  - **The 2FA gap**: Keeping the home line registered for bank codes is usually free for incoming texts, but the same line will charge a day pass the moment you answer a call or send one text.
  - **A data-only trip**: If you want no home-line charges at all, turn the home line off in settings; the phone then cannot use it abroad at all, which is more reliable than locking network selection, and it also cuts off the bank codes.
  - **Check your own carrier**: The numbers above are the US three. Every carrier defines the trigger itself, so read your own carrier's day-pass terms before you fly.

  ## Wi-Fi Calling is not free calling from anywhere

  Wi-Fi Calling lets the home line send calls and texts over Wi-Fi, and on iPhone it can also use the other line's data. It solves coverage, not cost, and it has to be set up before you leave.

  - **Turn it on at home**: Verizon states that an iPhone must be connected to the Verizon network in the US to activate Wi-Fi Calling, and that it cannot be switched on after you leave the country. Android phones can usually activate over any internet connection.
  - **Free only to your own country**: AT&T and Verizon bill Wi-Fi calls to home-country numbers at no extra charge from abroad. Other countries are not free: on AT&T postpaid the call follows your international add-on, so it sits inside the day fee with International Day Pass and is billed per minute without one, and only Prepaid uses straight international long-distance rates.
  - **Texts are normal texts**: AT&T counts Wi-Fi Calling texts as regular messages, charged under your plan.
  - **Some countries block it**: AT&T lists 13 destinations where Wi-Fi Calling cannot be used: China, Cuba, North Korea, India, Iran, Israel, Pakistan, Saudi Arabia, Sudan, Syria, Turkey, the United Arab Emirates and Vietnam. Some networks also restrict internet calling in general.
  - **Emergency calls go home**: In the US, the address you register for E911 is your home address, and emergency calls route to that registered location. Use the local emergency number, not the home one.
  - **Toll-free numbers often fail**: 800 and 888 numbers frequently do not work from abroad, and AT&T's Wi-Fi Calling also cannot dial 211, 311, 511 or 811. Keep a normal-rate international number for the bank.
  - **It is not "Home Line using Cellular Data"**: That phrase appears in Apple's description of the status bar, not as a menu item. What you switch on is Wi-Fi Calling, on the home line, before departure.

  ## Will the bank's 2FA text still arrive?

  This is the question the whole setup exists to answer, and it has a real answer: SMS is not data, but a bank code is not guaranteed either.

  - **SMS is not data**: Receiving a text does not need mobile data and does not use the travel eSIM. A data-only travel plan is not a reason for codes to stop.
  - **But the home line must be registered**: To receive a text abroad the home line has to attach to a network in the country you are in, which is exactly where voice and SMS roaming rules apply.
  - **Picture codes can break**: With data roaming on for the data line, the voice-only line loses Visual Voicemail and MMS, per Apple's footnote. If your bank sends picture or MMS codes, ask for SMS or switch to the app.
  - **Test before you fly**: Trigger a code from the bank app while you are still at home, and check that the number on file is the one you are keeping. Also log in once so the bank has a recent device record.
  - **Set up a backup while at home**: An authenticator app or the bank's own push approval, printed recovery codes, and a second number someone can reach. These are the only things that work when a code does not arrive.
  - **Warn the bank**: Many banks block logins from a new country or refuse to send codes abroad. Tell them the travel dates and ask which second factor they support.
  - **Keep the right phone number**: Store the bank's international or collect number, not only the 800 line, because the toll-free one often will not connect from abroad.

  ## Step 5: choosing the plan behind all this

  Once the phone is set up, the plan decides what happens on landing day. Judge it on the clock, the network and the limits, not on the headline price.

  - **When validity starts**: There are three possible triggers (purchase, installation, first connection) plus an expiry window. Ubigi's SmartStart starts on the first connection in a covered area, and the plan must be used within six months of purchase; if you buy while already in coverage it starts at once. Airalo starts most packages on the first connection and a few at installation. Saily activates when you land, and activates itself 180 days after purchase if you never do.
  - **First-connection starts are the norm**: All three work that way by default, so "validity starts on connection" is not a reason to pick one provider. What is worth checking is the expiry window and whether your package is one of the rare install-triggered plans.
  - **Which network, and 5G**: Look up the local operator the plan uses in your destination and whether 5G is included. Speed varies because traffic is often routed back through the provider's home network in another country, not because of a peering tier.
  - **Hotspot and fair use**: Airalo and Saily allow hotspot, but that is not universal. Unlimited plans usually throttle: Airalo's unlimited runs at full speed up to 3 GB a day, then slows and resets every 24 hours, so check the high-speed cap if you work from a laptop.
  - **Coverage of the actual places**: Country lists often exclude islands and territories. Check the specific place, not the region label.
  - **Where to buy**: Buy on the provider's own site rather than a reseller, so the package details and validity policy are readable before payment. The three sites below are the official ones; none of these links is an affiliate link.

  - [Ubigi official site](https://cellulardata.ubigi.com/): Travel eSIM plans by destination; SmartStart validity and the six-month window are on each plan page.
  - [Airalo official site](https://www.airalo.com/): Country, regional and global packages; check the validity policy of the specific package.
  - [Saily official site](https://saily.com/): Country plans with automatic activation on arrival and a 180-day activation window.

  ## Step 6: landing day, in this order

  If data does not work on arrival, resist reinstalling anything. Work through the settings in this order, and only then contact support.

  - **Confirm the three settings**: Travel line on, selected as the data line, data roaming on for that line.
  - **Reset the radio**: Airplane mode on for ten seconds, then off; restart the phone if nothing changes.
  - **Check activation**: Ubigi starts when the line is switched on in a covered area, Saily activates on landing, Airalo connects when a supported network is in range. If your plan covers a single country, make sure that is the country you are in.
  - **Network selection**: Leave it automatic the first time. Manual selection is for when you can see a network your provider lists but the phone will not join.
  - **Test in order**: Load a page with Wi-Fi off, then try hotspot, then have someone send you an SMS.
  - **Then ask support**: In the provider's app, check the plan status and remaining data before you message them; screenshots of the SIM settings and any error code shorten the exchange.

  ## FAQ

  - **Can I test the travel eSIM at home?**: You can test installation and that the line appears. You cannot test data, because travel plans connect only inside their coverage area, and a plan that covers your home country starts counting the moment you use it.
  - **Do I have to turn off my home SIM?**: Only if you do not need SMS. For bank codes, keep the home line on with Data Roaming off and avoid answering calls or sending texts on it.
  - **Will an incoming bank text trigger a day pass?**: Not on Verizon or AT&T, whose pages list calls, sent texts and data as the trigger and rate received texts as domestic. Other carriers differ, so check your own.
  - **Is Wi-Fi Calling free?**: Calls to home-country numbers are free on AT&T and Verizon. Calls to other countries are not: on AT&T postpaid they follow your international add-on, inside the day fee with International Day Pass and per-minute without one, with straight international rates only on Prepaid, and some countries block Wi-Fi Calling entirely.
  - **Does the travel eSIM need Data Roaming on?**: Yes. Saily requires it on its eSIM and states there is no extra charge; the flag simply allows the profile to use partner networks.
  - **What if I delete the eSIM by mistake?**: It depends on the provider. Airalo's public-app eSIMs normally cannot be reinstalled and need a new purchase; Ubigi allows up to five reinstalls; Saily reinstalls from the app under the same login.

  ## Caveats and open questions

  - **Cellular Data Switching**: Apple's documentation connects "borrowing the other line's data for Wi-Fi Calling" to this switch being on, then adds that switching does not work while the data line is roaming; Saily recommends switching it off. Both are official and they conflict, so this page treats Wi-Fi Calling over the eSIM's data as something to test after landing.
  - **Wi-Fi Calling country list**: AT&T's 13-destination list was read on 13 December 2026 and can change without notice; check your carrier's page before relying on it.
  - **Fees are US-specific**: The 12 USD and 6 USD figures are Verizon and AT&T. The mechanics (what triggers a day pass, what is billed per minute) differ by country and carrier.
  - **Two Airalo apps behave differently**: The new app has no separate installation trigger for validity; older public-app packages can start at installation. Read the validity policy of the specific package.
  - **Menu names move**: iOS alternates between Cellular, Mobile Data and Mobile Service by region; Samsung renamed SIM card manager to SIM manager. Follow the labels, not this page's wording.
  - **Mainland China install rule**: Apple's restriction on installing non-mainland profiles inside mainland China applies to iPhones bought there. Confirm with your provider before planning to install at home.
  - **Ubigi 1 GB run**: Our own pre-flight test used a free 1 GB Ubigi plan (a TAROM passenger offer; conditions on the entry page). It confirmed installation and that the line appears; nothing about data could be confirmed before landing.
  - **Activation varies by province and card**: China Mobile's national page gives GMKT while Beijing Mobile's page uses KTGM, China Unicom needs the permission in place first, and China Telecom treats postpaid New Tianyi International cards and prepaid cards differently. The steps above are what each carrier's own pages say; check your own number with the carrier before you fly.

  ## Related on this site

  Once the setup passes, the next questions are usually whether the phone can hold an eSIM at all, how to test that without buying a plan, and where the cheapest data comes from.

  - [eSIM compatible phones: the 2026 list by brand](/en/guides/esim-compatible-phones-devices-list/): whether your model and region can hold an eSIM →
  - [Free test eSIM QR codes](/en/guides/free-test-esim-qr-codes/): two public codes for checking that the phone installs profiles →
  - [Free eSIM trials in 2026](/en/guides/free-esim-trials/): offers that include data, and what each one asks for →
  - [Why apps still detect your real region on a travel eSIM](/en/guides/why-apps-detect-real-region-on-roaming-esim/): what else the phone reports besides its data IP →
  - [Free 1 GB Ubigi world eSIM (TAROM passengers)](/en/d/tarom-ubigi-free-1gb/): the card we ran the install check with; conditions on the entry page →

  ## Sources

  - [Using Dual SIM with an eSIM](https://support.apple.com/en-us/109317): one data line at a time, Allow Cellular Data Switching, the resting No Service state and the Visual Voicemail and MMS footnote (22 Oct 2026).
  - [Using eSIM with your iPhone in China mainland](https://support.apple.com/en-us/123879): the five China-market models, the two-eSIM limit and the rule that non-mainland profiles cannot be installed inside the mainland (9 Sep 2026).
  - [Stay connected with Wi-Fi Calling](https://www.att.com/support/article/wireless/KM1063258/): the 13 destinations without Wi-Fi Calling, billing for calls to US and third-country numbers, E911 and the 211/311/511/811 limits.
  - [AT&T International Day Pass terms](https://www.att.com/legal/modal/idpassets/fragment/legal/prod/legalmodal/support/km-solution-ids/km145/km1458476.html): 12 USD a day, 6 USD for each additional line, the trigger list, and received texts rated as domestic.
  - [Verizon TravelPass](https://www.verizon.com/plans/international/international-travel/travel-pass/): 12 USD a day, 6 USD in Mexico and Canada, and the usage that starts a 24-hour session.
  - [Verizon Wi-Fi Calling FAQs](https://www.verizon.com/support/wifi-calling-faqs/): iPhone activation on the US network before departure, billing for calls abroad, and the registered E911 address.
  - [Saily: how to activate your eSIM before and after you travel](https://support.saily.com/hc/en-us/articles/15751572038300-How-to-activate-your-Saily-eSIM-before-and-after-you-travel): install at home, roaming on, data switching off, no testing before arrival.
  - [Saily: data plan management](https://support.saily.com/hc/en-us/articles/21484628749084-Saily-data-plan-management): the 180-day window and automatic activation.
  - [Airalo: when can I use my eSIM](https://www.airalo.com/help/getting-started-with-airalo/E8DFWD88SHUX/when-can-i-use-my-esim/EQOCBMXDPSB2): coverage-area connection, validity policy and install-triggered packages.
  - [Airalo: how data amounts and validity work](https://www.airalo.com/help/my-account-airmoney/QT1HK3HU71BG/how-do-data-amounts-and-validity-periods-work-for-esim-packages/8KC1GEAUTAL0): 3 GB a day at full speed on unlimited plans, and how data is shared across the validity period.
  - [Airalo: can I reinstall my eSIM](https://www.airalo.com/help/using-managing-esims/ZSEEHBT5HW6F/can-i-reinstall-my-esim/54MPGHA4TCY1): public-app eSIMs usually cannot be reinstalled, while the new app can set the device up again without limit.
  - [Ubigi: when does my data plan activate](https://cellulardata.ubigi.com/help-center/faq/esim-data-plan/when-does-my-ubigi-data-plan-activate/): SmartStart, the six-month expiry and the immediate start inside coverage.
  - [Ubigi: installing the eSIM profile](https://cellulardata.ubigi.com/help-center/faq/faq-ubigi-ecommerce/installing-my-esim-profile-with-a-wi-fi-connection/): an internet connection over Wi-Fi or cellular data is required, and a stable Wi-Fi network is recommended.
  - [Ubigi: re-installation and error messages](https://cellulardata.ubigi.com/help-center/faq/ubigi-esim-service/ubigi-esim-profile-re-installation-and-error-messages/): the five-reinstall limit and the need to delete the profile on the old device first.
  - [China Mobile: international and HK/Macau/Taiwan roaming](https://www.10086.cn/roaming/yewu/ktgn/): 0 yuan, activation without a deposit, the SMS keywords and the online route.
  - [China Mobile: VoLTE international roaming](https://www.10086.cn/roaming/yewu/volte/hb/): partner networks listed by destination, and incoming SMS shown as free in the VoLTE IMS SMS rate table.
  - [China Mobile Beijing: international service page](https://service.bj.10086.cn/bjyd/web/service/myzq/service.html): Beijing's keyword is KTGM against the national GMKT, and the overseas hotline +86 138 0010 0186 is free from a China Mobile number.
  - [China Unicom: international and HK/Macau/Taiwan roaming](https://iservice.10010.com/load/business/international/roaming.html): without the roaming permission the page sends the user to a store with their ID and a deposit; orders go through once it is in place.
  - [China Telecom Guangdong: roaming FAQ](https://m.gd.189.cn/manyou/m/faq.html): the postpaid New Tianyi International card, voice-only roaming, and the overseas hotline +86 189 1891 0000 free to call while roaming.
  - [China Telecom Guangdong: roaming rates](https://m.gd.189.cn/manyou/intro_pay.html): receiving texts free while roaming; its notice board also carries a separate announcement on prepaid voice and SMS roaming.

  ## About the links in this guide

  The provider names above link to their own official sites. As of 13 December 2026 CLMOW has no affiliate or referral agreement with Ubigi, Airalo or Saily, so no link in this guide earns us a commission; the descriptions are written from the public help pages and terms listed under Sources.
---
主号能不能收到银行验证码、旅行卡会不会悄悄开机就扣日费，这两件事在出发前十分钟里就能查清楚大半。但它们都压在一个前提上：主号在目的地得先有信号——运营商在当地没有漫游合作，或者号码的漫游功能没开，验证码一条也到不了，而这只能出发前查。这一页是行前检查清单，不是套餐评测：先说清哪些事手机在出发前真的能验证、哪些必须落地才知道，再看是哪个开关在决定账单。菜单路径按 2026 年 12 月的 iPhone 与 Android 写；日费数字取美国三大运营商，机制部分各国通用。

## 先说结论：出发前能做完的六件事

- **主号能漫游**：主号在目的地连得上网络、漫游功能是开着的，验证码才到得了，数据漫游仍然关着。见第零步。
- **解锁**：iPhone 在设置 > 通用 > 关于本机 > 运营商锁定 看到「无 SIM 卡限制」才算解锁；Android 没有这一页，要问运营商或拿别家的卡试。
- **装得上**：旅行 eSIM 应该在家用 Wi-Fi 装上（在大陆境内要出境后才装得上，见第二步），并在设置里多出一条线路。Android 能看到「添加 eSIM」不等于手机已解锁。
- **线路摆对**：旅行 eSIM 是唯一允许用移动数据的线、也是唯一开着数据漫游的线；主号的数据漫游关掉。
- **出发前测不了的**：移动数据、热点、走 eSIM 数据的 Wi-Fi Calling、银行验证码能不能到。覆盖本国的套餐一开机就开始计时。
- **最值钱的那个开关**：主号关数据漫游。它拦住数据触发的日费，但拦不住语音和短信的漫游费。

## 第零步：先确认主号在目的地能漫游、有信号

这一步排在解锁和装卡前面。主号是留着收短信的那张，它到不了目的地的网络，后面的设置都没有意义：没有信号就没有验证码，而这件事在境外才发现，往往当场补不上——补开通要等客服，卡种不支持的话连客服也救不了。在家先把两件事做实：运营商在当地有漫游合作，号码的漫游功能是开着的。

- **查覆盖和当地合作网络**：每家运营商的国际漫游页都会按目的地列出能用的当地网络，名单里没有这个国家，落地就没有信号；只列了个别网络时，能不能连上还要看当地。香港的 csl、SmarTone、3HK、中国移动香港和美国的 AT&T、Verizon、T-Mobile 都在自己官网列漫游目的地；预付费卡和虚拟运营商的漫游能力各不相同，以它们自己的覆盖页为准。
- **中国大陆三家要先开通**：中国移动的「国际/中国港澳台漫游」一个功能就含港澳台，功能本身 0 元，短信、官网、10086 和营业厅都能办（全国页的示例是发 GMKT 到 10086，北京移动自己的页面用的是 KTGM，各省指令并不统一）；中国联通要先开通「国际漫游权限」，没开通时它的办理页提示带有效身份证及押金去营业厅，开通后才能办漫游业务；中国电信的漫游问答写的是后付费新天翼国际卡能在漫游专区或营业厅开通，而且可以只申请语音漫游、不开数据，预付费卡另有一套规定。开通的是运营商那边的功能，与手机上的「数据漫游」开关不是一回事。
- **漫游只用来收短信**：主号得留在网络上才收得到验证码，但手机上它的数据漫游要关掉，也不选它做数据线。境外接收普通短信通常免费——中国移动 VoLTE 国际漫游资费表的「收短信」一栏是免费，中国电信的资费页也写明接收短消息免费——发短信和接打电话照常计费，具体以你的运营商为准。
- **别把这一步留到落地**：真到境外才发现没开通，还能拨服务热线补办——中国移动 +86 138 0010 0186（移动号码拨打免费）、中国电信 +86 189 1891 0000；但能不能补开还看卡种和状态，所以能在家办就在家办。

## 第一步：确认手机已解锁、能装 eSIM

eSIM 配置文件是写进机身 eUICC 的，运营商锁会直接拒绝别家的配置文件——硬件在也一样。这一步必须先过，后面所有设置都建立在它上面。

- **iPhone 看锁定**：设置 > 通用 > 关于本机 > 运营商锁定，要显示「无 SIM 卡限制」。部分地区把「蜂窝网络」叫「移动数据」或「移动服务」，但运营商锁定这一行都在「关于本机」里。
- **Pixel**：设置 > 网络和互联网 > SIM 卡 > 添加 SIM 卡 > 设置 eSIM；装好的配置文件也出现在同一个 SIM 卡列表里。
- **三星**：设置 > 连接 > SIM 卡管理器 > 添加 eSIM；安卓菜单名从 SIM card manager 改成 SIM manager，中文界面两版都显示「SIM 卡管理器」。
- **Android 的锁定状态**：安卓没有统一的页面显示有没有锁，而且看得到「添加 eSIM」也证明不了什么——有锁机一样显示。可靠的查法是运营商的 App、直接问运营商，或插一张别家的卡看能不能注册。想零成本试，用公开的测试 eSIM 二维码，看手机肯不肯接受一个配置文件。
- **看 EID**：拨号盘输入 \*#06#，出现 32 位 EID 说明机身里有 eUICC；只显示 IMEI 的机器装不了 eSIM。
- **没有卡槽可退**：iPhone Air、iPhone Duo、美版 iPhone 14 及以后，以及纯 eSIM 的地区版本都没有卡槽；这类机器上 eSIM 装不进去，机场没有实体卡方案。

## 第二步：在家把旅行 eSIM 装好，只装一次

安装是出发前能彻底做完的部分，值得趁客服在线、Wi-Fi 稳定的时候做。把它当成装一次就别再碰的东西。

- **找个稳的网络装**：安装要联网，Wi-Fi 或蜂窝数据都行，Ubigi 建议用稳定的 Wi-Fi；Saily 另补一条：正在通话会阻断安装。
- **装完别删**：激活码与二维码大多只能扫一次。Airalo 写明公开版 App 的 eSIM 一般不能重装、只能重新买（新版 App 可以无限次重设）；Ubigi 同一个配置文件最多可重装 5 次；Saily 用同一账号在 App 里可以重装，但 App 里的「Delete eSIM」是永久的，要删线请到手机设置里删。
- **在大陆境内先别装**：大陆买的 iPhone，Apple 要求打开定位服务，且写明境外运营商的 eSIM 在大陆境内装不了；这类机型最多同时两张 eSIM，加旅行卡前可能要先删一张，而删掉的大陆 eSIM 回国后只能去营业厅恢复。
- **先看有效期规则**：少数套餐从安装那一刻起算，而不是首次连网，所以扫码之前先看清套餐详情里的 validity policy。
- **当场改名**：把线命名为「旅行」或「数据」。后面每一步都要指这条线，「eSIM 2」这种名字很容易和主号搞混。

## 第三步（iPhone）：两条线路谁负责什么

iOS 同一时间只有一条线能走蜂窝数据。它没有「给主号单独关数据」的开关；做法是选定哪条线出数据，再用漫游设置守住它。

- **数据线**：设置 > 蜂窝网络 > 蜂窝数据，选中旅行 eSIM。选完之后主号就不再出数据。
- **主号关数据漫游**：设置 > 蜂窝网络 > 主号 > 数据漫游，关。这是拦住数据日费的那个开关。
- **旅行 eSIM 开数据漫游**：Saily 明确要求在自己的 eSIM 上打开数据漫游，并说明不额外收费；Ubigi、Airalo 也是靠这个开关连合作网络。旅行线保持打开。
- **允许蜂窝数据切换**：Saily 建议关掉，避免手机回落到主号数据。Apple 的页面写的是「另一条线借用本线的数据打 Wi-Fi 电话」时这个开关要打开，脚注又说数据线在漫游时这个切换不起作用。旅行 eSIM 在境外本来就在漫游，按那条脚注这个切换也用不上，所以关掉不损失什么，Wi-Fi Calling 靠真 Wi-Fi 就行。
- **主号留着还是关掉**：要收短信和银行验证码就留着——主号必须注册在境外网络上才收得到。想彻底避免任何语音短信计费就关掉，代价是验证码也一起停了。
- **关数据漫游管不到什么**：语音通话和短信照样漫游、照样按运营商规则计费。关数据漫游是数据保险，不是免单。
- **Apple 那条脚注要记住**：数据线开着数据漫游时，只做语音的那条线会停用 Visual Voicemail 与 MMS。银行如果用图片彩信发验证码，看起来就像收不到。

## 第四步（Android）：只有四个开关

安卓更简单，但各家叫法不同。要找的是：一个默认数据 SIM、主号关漫游、旅行 eSIM 开漫游、没有任何「自动切换」在捣乱。

- **默认数据 SIM**：设置 > 网络和互联网 > SIM 卡（Pixel）或 连接 > SIM 卡管理器（三星），把旅行 eSIM 设为移动数据用的那张。
- **主号关漫游**：在同一个 SIM 卡管理里打开主号，关掉数据漫游；有些安卓机的漫游开关是整机一个、不是每条线各一个（Airalo 帮助页写明安卓的数据漫游通常对所有在用 SIM 生效），这种机型直接把主号 SIM 关掉更稳。
- **旅行 eSIM 开漫游**：把 eSIM 的数据漫游打开；旅行服务商走的是合作网络，需要这个标记。
- **没有「数据切换」这一项**：安卓没有 Allow Cellular Data Switching 这条。如果设置里出现「自动切换 SIM / 网络以获得更好数据」，关掉；重启后回头确认默认数据 SIM 没有被改回去。

## 为什么这些设置重要：漫游日费是怎么被触发的

日费不是你能忘掉的订阅，它是手机在境外一用主号就开始的。下面几条都取自运营商自己的页面，直接决定一条银行短信会不会换来一天的费用。

- **Verizon TravelPass**：每天 12 美元，墨西哥与加拿大 6 美元。在 TravelPass 国家拨出或接听电话、发短信、用数据就开一个 24 小时计费段；收到的短信不在触发清单里。
- **AT&T International Day Pass**：每天 12 美元，同一天多一条线加 6 美元；套餐本身含墨加的话，在墨西哥与加拿大不收日费。第一次用数据、拨出或接听电话、发短信就开始，而且如果你在境外用手机又没有别的国际功能，AT&T 会自动帮你加上；收到的短信按国内短信计，不触发日费。条款还写明，不想付日费就在设备设置里关掉数据漫游与 Wi-Fi Calling。
- **T-Mobile**：多数套餐已经自带 200 多个目的地的无限短信和慢速数据，没有「悄悄触发」的日费问题，买之前先看自己套餐。
- **2FA 的空档**：为收银行验证码把主号留在网络上，收短信通常不花钱，但同一条线只要你接一个电话或发一条短信，日费就来了。
- **纯数据行程**：想彻底不产生主号费用，就在设置里把主号关掉，手机在境外根本用不上它；这比手动锁网络更可靠，代价同样是收不到验证码。
- **以你自己运营商为准**：上面的数字是美国三家。每家都自己定义触发条件，出发前读一遍自家运营商的日费条款。

## Wi-Fi Calling 不是「免费打全球」

Wi-Fi Calling 让主号借 Wi-Fi 收发电话短信，iPhone 上还能借另一条线的数据。它解决的是信号，不是费用，而且必须出发前就打开。

- **在家就先开**：Verizon 写明 iPhone 要在美国连上 Verizon 网络才能开启 Wi-Fi Calling，出境后无法开通。安卓一般只要有网络就能开。
- **只对本国号码免费**：AT&T 与 Verizon 都写：在境外用 Wi-Fi 打回美国号码不额外收费。第三国不免费：AT&T 后付费按你选的国际方案计，有 International Day Pass 就在日费内、没有就按分钟计，只有 Prepaid 才按国际长途标准计费。
- **短信按普通短信算**：AT&T 写明 Wi-Fi Calling 发出的短信和普通短信一样按套餐计费。
- **有国家直接不能用**：AT&T 列出 13 个不能使用 Wi-Fi Calling 的国家：中国、古巴、朝鲜、印度、伊朗、以色列、巴基斯坦、沙特、苏丹、叙利亚、土耳其、阿联酋、越南。部分网络也会限制一般的网络电话。
- **紧急电话会打回本国**：美国的 E911 登记地址是你家地址，紧急呼叫按登记地址路由。在境外要打当地急救号码，别指望它。
- **免费电话常常打不通**：800、888 这类号码在境外经常拨不出去，AT&T 的 Wi-Fi Calling 也打不了 211、311、511、811。银行要留一个普通国际号码。
- **它不叫「Home Line using Cellular Data」**：那句话出现在 Apple 对状态栏的描述里，不是菜单项。你要打开的是主号上的 Wi-Fi Calling，在出发前。

## 银行的 2FA 短信还能收到吗

整个设置就是为了回答这个问题，而它确实有答案：短信本身不是数据，但验证码也不是一定能到。

- **短信不是数据**：收短信不需要移动数据，也不走旅行 eSIM。纯数据旅行卡不是验证码收不到的理由。
- **但主号必须在网上**：要在境外收到短信，主号得附着在当地的某个网络上，而这正是语音与短信漫游规则生效的地方。
- **图片验证码会断**：数据线开着数据漫游时，只做语音的线会停用 Visual Voicemail 与 MMS（Apple 脚注）。银行如果发彩信或图片验证码，就要改要短信码，或者改用 App。
- **出发前先试一次**：还在家时用银行 App 触发一次验证码，确认预留号码就是你要保留的那个；顺手登录一次，让银行留下最近的设备记录。
- **在家把备用方案配好**：验证器 App 或银行 App 的推送确认、打印出来的恢复码、一个别人能打通的第二号码。验证码不到时，只有这些能救场。
- **提前通知银行**：很多银行会拦新国家的登录、或拒绝向境外发验证码。出发前告诉银行行程日期，并问清他们支持哪种第二验证方式。
- **留对号码**：存银行的国际或对方付费号码，别只存 800 那条——境外经常打不通。

## 第五步：挑套餐时看这几件事

手机摆对之后，套餐决定落地那天顺不顺。看起算时钟、看当地网络、看限制，别只看单价。

- **有效期从哪一刻起算**：可能是购买、安装、首次连网三种之一，另外还有一条过期窗。Ubigi 的 SmartStart 在覆盖区首次连网时起算，购买后 6 个月内必须用掉，人已经在覆盖区则买了立即起算；Airalo 多数套餐首次连网起算，少数从安装起算；Saily 落地自动激活，180 天没激活就自动激活。
- **首次连网起算是常态**：三家默认都这样，所以「首次连网才起算」当不了挑服务商的标准。真正要看的是过期窗，以及你买的这份是不是那少数「安装即起算」的套餐。
- **落地接哪家网、有没有 5G**：查清目的地用的是哪家当地运营商、套餐含不含 5G。速度差异多半来自数据要绕回服务商在其本国的接入点，不是什么 peering 层级。
- **热点与公平使用**：Airalo、Saily 都允许热点，但不是所有服务商都允许。「无限」套餐通常会限速：Airalo 的无限套餐每天前 3GB 全速，之后降速、每 24 小时重置；要用笔记本办公就先把高速额度看清楚。
- **覆盖到你真正要去的地方**：国家清单经常不含离岛与属地，按具体地点核对，不要只看区域名。
- **在哪买**：在服务商自己的官网买，不走第三方转卖，套餐详情与有效期规则在付款前就能读到。下面三家是官网，这三条都不是联盟链接。

- [Ubigi 官网](https://cellulardata.ubigi.com/)：按目的地分的旅行 eSIM 套餐；SmartStart 的起算规则与 6 个月窗口写在套餐页上。
- [Airalo 官网](https://www.airalo.com/)：国家、区域与全球套餐；要看具体那份套餐的 validity policy。
- [Saily 官网](https://saily.com/)：按国家的套餐，落地自动激活，180 天激活窗。

## 第六步：落地当天的排查顺序

落地发现没数据，先别重装任何东西。按下面顺序走完，再去找客服。

- **先确认三个设置**：旅行线是开的、被选为数据线、这条线的数据漫游是开的。
- **重置射频**：飞行模式开十秒再关；没反应就重启手机。
- **确认激活**：Ubigi 在覆盖区打开线路即开始，Saily 落地激活，Airalo 连上支持的网络就通。单国套餐要确认你到的就是这个国家。
- **网络选择**：第一次留在自动。手动选择只在你能看到服务商列出的网络、但手机连不上时用。
- **按顺序测**：关掉 Wi-Fi 开网页，再试热点，最后让人给你发一条短信。
- **再找客服**：先看服务商 App 里的套餐状态与剩余流量，再把 SIM 设置截图和报错代码一起发过去，来回会短很多。

## 常见问题

- **出发前能测旅行 eSIM 吗？**：能测安装和线路是否出现，测不了数据——旅行套餐只在覆盖区内才连得上，而覆盖本国的套餐一用就开始计时。
- **一定要关掉主号吗？**：只有完全不需要短信时才关。要收银行验证码就留着主号、关掉数据漫游，并且别在这条线上接电话或发短信。
- **收到银行短信会触发日费吗？**：Verizon 与 AT&T 都不会，它们的页面把拨出或接听电话、发短信、用数据列为触发项，收到的短信按国内计。其他运营商不同，要自己查。
- **Wi-Fi Calling 免费吗？**：AT&T 与 Verizon 打回本国号码免费；打其他国家不免费——AT&T 后付费按你选的国际方案计（有 International Day Pass 在日费内、没有就按分钟计），只有 Prepaid 按国际长途标准计，而且有些国家完全不让用 Wi-Fi Calling。
- **旅行 eSIM 要开数据漫游吗？**：要。Saily 明确要求自己的 eSIM 打开数据漫游，并说明不额外收费；这个开关只是允许配置文件使用合作网络。
- **不小心把 eSIM 删了怎么办？**：看服务商。Airalo 公开版的 eSIM 一般不能重装、要重新买；Ubigi 最多可重装 5 次；Saily 用同一账号在 App 里重装。

## 提醒与待核实

- **允许蜂窝数据切换**：Apple 的文档把「另一条线借本线数据打 Wi-Fi 电话」和这个开关打开写在一起，脚注又说数据线在漫游时切换不起作用；Saily 建议关掉。两份官方说法冲突，所以本页把「走 eSIM 数据的 Wi-Fi Calling」列为落地后实测。
- **Wi-Fi Calling 国家清单**：AT&T 这 13 个目的地是 2026-12-13 读到的，随时会变，靠它之前先看运营商当前页面。
- **日费是美国口径**：12 美元与 6 美元来自 Verizon 与 AT&T。触发条件、按分钟计费的规则，各国各运营商都不一样。
- **Airalo 两个 App 行为不同**：新版 App 的有效期没有单独的「安装」触发；旧公开版的部分套餐会安装即起算。要看具体那份套餐的 validity policy。
- **菜单名会变**：iOS 按地区在「蜂窝网络」「移动数据」「移动服务」之间换；三星把「SIM 卡管理器」改成了「SIM 卡管理器」。按屏幕上的字找，不要死记这一页的写法。
- **中国大陆的安装限制**：Apple 那条「境外配置文件在大陆境内装不了」是针对在大陆购买的 iPhone。打算在家装的话，先和服务商确认。
- **Ubigi 1GB 的那次实测**：本站的行前实测用的是一张免费的 Ubigi 1GB 套餐（TAROM 乘客限定，条件见条目页）。它只验证了安装和线路出现，数据能不能用要落地才知道。
- **漫游开通按省份和卡种不同**：中国移动全国页给的是 GMKT，北京移动的页面用的是 KTGM，各省不一定一样；中国联通要先有漫游权限；中国电信后付费新天翼国际卡与预付费卡的规则也不同。上面写的是各家官方页面上的做法，出发前用自己的号码在客服或办理页查一次状态最稳。

## 站内相关

设置过关之后，接下来通常是三个问题：这台手机到底能不能装 eSIM、不买套餐怎样先测一次、以及最便宜的流量在哪。

- [eSIM 支持机型清单：按品牌与地区核对](/guides/esim-compatible-phones-devices-list/)：你的型号和销售地能不能装 →
- [免费 eSIM 测试二维码：先测手机能不能装](/guides/free-test-esim-qr-codes/)：两张公开测试码，验手机肯不肯下载配置文件 →
- [2026 免费 eSIM 盘点：额度与大陆可用](/guides/free-esim-trials/)：真的带流量的免费档，各家要什么条件 →
- [换了漫游 eSIM，App 为什么还认得出你](/guides/why-apps-detect-real-region-on-roaming-esim/)：除了数据线路的 IP，手机还在报哪些东西 →
- [免费 1GB Ubigi 世界 eSIM（TAROM 乘客限定）](/d/tarom-ubigi-free-1gb/)：本站验证「装得上」用的那张卡，条件见条目页 →

## 来源与参考

- [Using Dual SIM with an eSIM](https://support.apple.com/en-us/109317)：同一时间只有一条数据线、允许蜂窝数据切换、另一条线的「无服务」状态，以及 Visual Voicemail 与 MMS 的脚注（2026-10-22）。
- [Using eSIM with your iPhone in China mainland](https://support.apple.com/en-us/123879)：国行 5 个机型、最多两张 eSIM，以及境外配置文件不能在大陆境内安装（2026-09-09）。
- [Stay connected with Wi-Fi Calling](https://www.att.com/support/article/wireless/KM1063258/)：13 个不能用 Wi-Fi Calling 的目的地、打美国与第三国的计费、E911，以及 211/311/511/811 的限制。
- [AT&T International Day Pass 条款](https://www.att.com/legal/modal/idpassets/fragment/legal/prod/legalmodal/support/km-solution-ids/km145/km1458476.html)：每天 12 美元、同日加线 6 美元、触发清单，以及收到的短信按国内计。
- [Verizon TravelPass](https://www.verizon.com/plans/international/international-travel/travel-pass/)：每天 12 美元、墨西哥与加拿大 6 美元，以及什么使用会开启 24 小时计费段。
- [Verizon Wi-Fi Calling FAQ](https://www.verizon.com/support/wifi-calling-faqs/)：iPhone 要在美国网络上出发前激活、境外通话计费、E911 登记地址。
- [Saily：出发前后怎么激活 eSIM](https://support.saily.com/hc/en-us/articles/15751572038300-How-to-activate-your-Saily-eSIM-before-and-after-you-travel)：在家安装、开漫游、关数据切换、落地前测不了。
- [Saily：套餐管理](https://support.saily.com/hc/en-us/articles/21484628749084-Saily-data-plan-management)：180 天激活窗与自动激活。
- [Airalo：什么时候可以用我的 eSIM](https://www.airalo.com/help/getting-started-with-airalo/E8DFWD88SHUX/when-can-i-use-my-esim/EQOCBMXDPSB2)：覆盖区连网、有效期规则与安装即起算的套餐。
- [Airalo：流量与有效期怎么算](https://www.airalo.com/help/my-account-airmoney/QT1HK3HU71BG/how-do-data-amounts-and-validity-periods-work-for-esim-packages/8KC1GEAUTAL0)：无限套餐每天前 3GB 全速，以及流量怎么摊在有效期内。
- [Airalo：能不能重装 eSIM](https://www.airalo.com/help/using-managing-esims/ZSEEHBT5HW6F/can-i-reinstall-my-esim/54MPGHA4TCY1)：公开版一般不能重装，新版 App 可以无限次重设设备。
- [Ubigi：套餐什么时候激活](https://cellulardata.ubigi.com/help-center/faq/esim-data-plan/when-does-my-ubigi-data-plan-activate/)：SmartStart、6 个月过期，以及在覆盖区内购买立即起算。
- [Ubigi：安装 eSIM 配置文件](https://cellulardata.ubigi.com/help-center/faq/faq-ubigi-ecommerce/installing-my-esim-profile-with-a-wi-fi-connection/)：安装要联网，Wi-Fi 或蜂窝数据都行，建议用稳定的 Wi-Fi。
- [Ubigi：重装与报错](https://cellulardata.ubigi.com/help-center/faq/ubigi-esim-service/ubigi-esim-profile-re-installation-and-error-messages/)：同一配置文件最多重装 5 次，换机前要先在旧设备上删掉。
- [中国移动：国际/中国港澳台漫游功能](https://www.10086.cn/roaming/yewu/ktgn/)：功能资费 0 元、免预存开通，以及短信指令与在线办理。
- [中国移动：VoLTE 国际漫游](https://www.10086.cn/roaming/yewu/volte/hb/)：按目的地列出合作网络；VoLTE IMS 短信资费表里「收短信」一栏为免费。
- [中国移动北京：国际/港澳台业务客户服务页](https://service.bj.10086.cn/bjyd/web/service/myzq/service.html)：北京用 KTGM 开通长期漫游（全国页是 GMKT），出境后拨 +86 138 0010 0186 国际服务热线，移动客户免费。
- [中国联通：国际及台港澳漫游业务办理](https://iservice.10010.com/load/business/international/roaming.html)：未开通国际漫游权限时提示带有效身份证及押金去营业厅，开通后才能办理。
- [中国电信广东：国际及港澳台漫游问答](https://m.gd.189.cn/manyou/m/faq.html)：后付费新天翼国际卡可在漫游专区或营业厅开通、可只申请语音漫游，境外服务热线 +86 189 1891 0000 拨打接听免费。
- [中国电信广东：国际及港澳台漫游资费说明](https://m.gd.189.cn/manyou/intro_pay.html)：境外接收短消息免费；公告栏另列预付费国际/港台语音、短信漫游的开通公告。

## 关于本文的链接

上面提到的服务商名称都指向各自官网。截至 2026-12-13，本站与 Ubigi、Airalo、Saily 没有联盟或推荐协议，本文没有任何链接能带来佣金；描述内容全部依据「来源与参考」里列出的公开帮助页与条款。
