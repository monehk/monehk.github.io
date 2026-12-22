---
title: "免费 *.cd 域名能用吗？nic.cd 国际渠道断档真相、高风险避坑与替代方案"
url: free-cd-subdomain-risks
description: "想领免费 .cd 域名？先看注册局现状：IANA 记录缺 WHOIS/RDAP、无 DNSSEC，多家注册商停办或只续费，能免费拿到的其实都是别人母域下的三级子域名。"
category: cloud
date: 2026-12-09T20:42
verified: 2026-12-09
draft: false
lang: both
related_guides:
  - free-vps-2026
  - cloud-free-tier-comparison
read_note: "IANA .cd 根区记录（2026-08-04 更新）、nic.cd 注册局公告、Domeny.tv、InterNetX、EuroDNS、Site.eu、Instra 的 .cd 页面、OquMail 2026-11-26 刚果邮箱指南、Public Suffix List（2026-12-08 版），2026-12-09 逐页实读；本地经销渠道的现状、免费子域名平台的存续期官方没写，标待核实。"
title_en: "Are Free *.cd Subdomains Safe? International Channel Disruption, Manual Handling & Risks"
description_en: "Free .cd names are third-level domains under someone else's paid .cd. With no WHOIS, no DNSSEC and registrars suspending .cd, here is what it really costs you."
answer_en: "Free .cd names are third-level domains under someone else's paid .cd — .cd itself is the DR Congo's ccTLD at €50–129 a year — with no WHOIS server, no RDAP and no DNSSEC behind them. When the parent .cd fails to renew, every free subdomain under it fails at once and you hold no contract with the registry. If it has to be free, use a suffix with a real operator such as wwxx.uk or a PSL-listed freedns.my zone; checked 9 December 2026."
read_note_en: "IANA's .cd root record (last updated 4 August 2026), the nic.cd registry notice, the .cd pages at Domeny.tv, InterNetX, EuroDNS, Site.eu and Instra, OquMail's 26 November 2026 guide and the Public Suffix List (8 December 2026 version), all read on 9 December 2026; the state of the domestic dealer channel and how long each free-subdomain operator will last are not published and are marked unverified."
body_en: |
  People search for a free .cd domain because the two letters look like compact disc, or because they assume it works the way .cf and .tk once did. It has no official free tier, and the registry behind it still has no public WHOIS, no RDAP and no automatic registration path. This guide goes in the order that matters: which kind of .cd you can actually get, where the registry is stuck, how a stalled parent takes your name down with it, when it is still usable, and what to use instead.

  ## The short answer: treat *.cd as a throwaway

  - **No official free .cd**: .cd is the paid ccTLD of the DR Congo, €50–129 a year at the registrars still selling it; anything free is a third-level name under someone else's paid domain. See Step 1.
  - **The registry only works by hand**: IANA's record carries no WHOIS server and no RDAP, and no DNSSEC; Domeny.tv has stopped .cd and InterNetX renews existing names only. See Step 2.
  - **One stalled renewal kills the whole tree**: When the parent .cd cannot renew, every free subdomain under it fails at once, and you hold no contract with the registry. See Step 3.
  - **If it must be free, pick a suffix with a real operator**: A name under wwxx.uk or one of freedns.my's PSL-listed zones can go into your own Cloudflare. See Step 5.

  ## Step 1: work out which kind of .cd you have

  There are exactly two kinds in circulation, and only one of them is a domain you control.

  - **A paid .cd (second level)**: yourname.cd, sold through registrars. Site.eu lists €50.19 for the first year and €65.29 a year after; Instra lists $76 to register and $78.49 to renew; EuroDNS lists €129 a year.
  - **A free name under someone else's .cd (third level)**: DNSHE hands out names under cc.cd, bot.cd and l.cd, and freedns.my resells the same parents; ee.cd and zz.cd exist elsewhere. You get name.cc.cd, and the second-level domain stays with them.
  - **No official free route exists**: Nothing in IANA's record or the registry's notice offers a free tier, and no public record of one turned up; the Freenom years gave away .cf, .ga, .gq, .ml and .tk, never .cd.
  - **The price gap tells the story**: A real .cd costs dozens of euros a year, so a free platform is paying that renewal itself: the day it stops, your name goes with it.

  ## Step 2: where the registry is stuck

  Three things make .cd unusually hard to keep alive: the public record, the 2017 takeover, and what registrars do about it now.

  ### The record is missing what you need to check a domain

  - **No WHOIS server and no RDAP base URL**: Both fields read "-" in IANA's .cd record, so there is no standard way to look up a registration.
  - **Insecure delegation**: The zone is delegated without DNSSEC, so a hijacked or misrouted answer cannot be proven wrong by the resolver.
  - **The manager is still listed as OCPT**: The record was last updated on 4 August 2026 and names the Office Congolais des Postes et Télécommunications, with nic.cd as the website.
  - **Old and new names sit side by side**: The technical contact is listed with OCPT, the administrative contact with SCPT, its successor; do not read that as two registries arguing.

  ### The 2017 takeover left only SCPT able to accept registrations

  - The notice on nic.cd says SCPT (formerly OCPT) "is now the only operator authorized to accept registrations and updates for .CD domain names".
  - The same notice cancels the contract of CONIC, Webnet Africa and Mikuba over irregularities, and says the registry servers have moved under SCPT's control.
  - Registrars are asked to email support to regain accredited access, which is why .cd is still a manual, email-driven process rather than an API.

  ### What registrars do now

  - **Domeny.tv**: Its .cd page still says it is "not possible to process any .cd registrations, renewals or other transactions", with no date for resuming.
  - **InterNetX**: Renews existing names only, at €68.08 a year, and states that new registrations and transfers are not available.
  - **EuroDNS**: still lists .cd at €129 a year for registration and renewal, with an update and trade fee of €17 and a registration delay of 1–3 days.
  - **Site.eu**: €50.19 first year, €65.29 a year after, and restoring an expired .cd costs €274.59.
  - **Instra**: $76 to register on a two-day turnaround, with extra information required.
  - **Wholesale pulled out in 2017**: OquMail's guide records OpenSRS suspending .cd registrations, transfers and updates that October because it could not guarantee renewals.

  ## Step 3: how a broken international channel takes you down

  A free subdomain is only as alive as the domain above it, and that domain sits on the side of .cd that runs on email and manual tickets.

  1. **Renewal can stall out of your hands**: the parent owner renews through a registry that takes requests by hand; if that fails, every name under the domain stops resolving at once.
  2. **You cannot check or diagnose it**: with no WHOIS or RDAP you cannot see the domain's status, so you cannot tell whether the registry, the registrar or the DNS host is at fault.
  3. **A PSL listing is not safety**: Writing the operator into the Public Suffix List, as DNSHE did for cc.cd, bot.cd and l.cd, buys cookie isolation and certificate quotas, not a renewal.
  4. **Reputation comes from the neighbourhood**: Mail filters and sign-up forms judge the parent domain, and a free suffix that shares it inherits whatever spam arrives next door.

  > [!WARNING]
  > **The cause is management, not the front line**: Fighting continues in eastern DR Congo, but the registry sits in Kinshasa, in the west. .cd's international channel breaks because of the 2017 takeover, contract disputes and a manual process; OpenSRS gave political unrest as its own reason for leaving in 2017.

  ## Step 4: when it is still usable

  - **Fine for**: One-off tests, a tunnel back to a lab machine, a demo you will throw away this week, anything whose loss costs you nothing.
  - **Not for**: A real site, an API endpoint, email on your own domain, or anything meant to build search ranking and trust over months.

  ## Step 5: free, but on steadier ground

  If the point is a free name for a project you care about, use a suffix run by an operator that maintains it and is on the Public Suffix List, so Cloudflare accepts it as a domain and NS delegation works.

  - **[wwxx.uk free subdomains](/d/wwxx-uk-free-subdomain/)**: .wwxx.uk or .kk5.uk, email signup with no card, three per account, NS delegation and DNSSEC, already on the PSL.
  - **[FreeDNS permanent free domains](/d/freedns-my-free-domains-permanent/)**: 16 zones with free renewal; us.ci and de5.net are on the PSL, and the cc.cd, l.cd and bot.cd zones it resells carry exactly the .cd risk above.
  - **[DigitalPlat FreeDomain](/d/digitalplat-freedomain-dpdns/)**: .dpdns.org and .qzz.io at no registration fee, Cloudflare-ready.
  - **[is-a.dev](/d/is-a-dev-free-subdomain/)**: a .is-a.dev name through a GitHub pull request, reviewed by maintainers and usable behind Cloudflare.

  ## FAQ

  - **Is there any official free .cd subdomain?**: No. .cd is a paid ccTLD and neither IANA nor the registry publishes a free tier; what you find free is a third-level name under a domain someone else pays for.
  - **Why can't some registrars register or renew .cd?**: IANA's record has no WHOIS or RDAP, and the registry's notice says only SCPT may accept registrations and updates, by email. Domeny.tv has suspended .cd and InterNetX renews existing names only.
  - **Can I use a free *.cd for a site or email?**: Not if it needs to last. When the parent .cd fails to renew, every subdomain under it fails together, and a PSL listing does not give you a transfer or an appeal.
  - **What should I use instead?**: A free suffix run by an active operator, so it works with Cloudflare and can move with you; the entries in Step 5 are the ones our own checks cover.

  ## Caveats and open questions

  - **No official free tier on record**: We found no public record of a free .cd registration programme, which is not the same as proving none ever existed.
  - **The registry is not offline**: SCPT still runs the registry and deals with registrars by email; what breaks is the international, automated channel, not the whole zone.
  - **Prices move and exclude VAT**: The four figures are what the pages showed on 9 December 2026, before tax; the renewal price differs from the first year at Instra and Site.eu.
  - **Free platforms last as long as their owner**: The cc.cd, l.cd and bot.cd zones depend on DNSHE's own renewals, and no operator promises a term.

  ## Sources

  - [IANA .cd root zone record](https://www.iana.org/domains/root/db/cd): manager OCPT, blank RDAP and WHOIS fields, insecure delegation, last updated 4 August 2026.
  - [nic.cd registry notice](https://mail.nic.cd/conic.cd/): SCPT as the only operator authorised to accept .cd registrations, and the cancelled CONIC, Webnet Africa and Mikuba contract.
  - [Domeny.tv .cd](https://www.domeny.tv/en/domains/cd): the suspension wording and the absence of any registry timeline.
  - [InterNetX .cd knowledge base](https://help.internetx.com/en/tld/cd/): renewals of existing domains only, €68.08 a year, updated 2026-09-10.
  - [Site.eu .cd](https://site.eu/buy-cd-domain): €50.19 first year, €65.29 renewal, €274.59 restore, €21.39 change of owner.
  - [Instra .cd](https://www.instra.com/en/domain-names/the-democratic-republic-congo/cd-domain-registration/cd): $76 registration, two-day turnaround, extra information required.
  - [EuroDNS .cd](https://www.eurodns.com/domain-extensions/cd-domain-registration): €129 registration and renewal, €17 update and trade, 1–3 day registration delay.
  - [OquMail: free business email in DR Congo](https://oqumail.com/blog/free-business-email-in-dr-congo): 26 November 2026; the 2017 wholesale suspension and the SCPT notice.
  - [Public Suffix List](https://publicsuffix.org/list/public_suffix_list.dat): .cd as a TLD, and the DNSHE private entries for cc.cd, bot.cd and l.cd.
  - [Events RDC: une interview sur la gestion du .cd](https://www.eventsrdc.com/la-gestion-du-cd-cest-en-2017-que-sa-gestion-a-quitte-lafrique-du-sud-pour-etre-geree-par-la-scpt-et-depuis-nous-connaissons-des-problemes-mohamad-ibrahim/): a Kinshasa hoster describing the manual, email-only registry after 2017.

  ## Related on this site

  - [wwxx.uk free subdomains: .wwxx.uk or .kk5.uk, Cloudflare-ready](/d/wwxx-uk-free-subdomain/)
  - [FreeDNS permanent free domains: 16 zones with free renewal](/d/freedns-my-free-domains-permanent/)
  - [DigitalPlat FreeDomain: .dpdns.org and .qzz.io, no registration fee](/d/digitalplat-freedomain-dpdns/)
---
搜「免费 .cd 域名」的人，大多是被那两个字母吸引：以为是 Compact Disc，或者以为它像当年的 .cf、.tk 一样能白领一个像样的地址。事实是 .cd 没有官方免费通道，注册局到今天也没有公开的 WHOIS、没有 RDAP，注册还靠发邮件。这篇按「你领到的是哪一种 .cd → 注册局卡在哪 → 出事怎么砸到你 → 还能不能用 → 换什么更稳」的顺序讲完，再决定要不要领。

## 先说结论：*.cd 只适合当一次性测试场

- **没有官方免费 .cd**：.cd 是刚果（金）的收费国家顶级域，还在卖的注册商报价 €50–129 一年；能免费领到的都是别人母域下的三级名。见第一步。
- **注册局只有手工渠道**：IANA 记录里没有 WHOIS 服务器、没有 RDAP，也没上 DNSSEC；波兰 Domeny.tv 停办，德国 InterNetX 只给续费——新注册要发邮件给注册局。见第二步。
- **一次续费失败，整棵树一起死**：母域续不上，底下所有免费子域名同时失效，而你和注册局之间没有任何合同关系。见第三步。
- **要免费就选有运营方撑着的后缀**：wwxx.uk，或 freedns.my 里已进公共后缀列表的区，至少能塞进自己的 Cloudflare、以后能搬走。见第五步。

## 第一步：先分清你领到的是哪一种 .cd

市面上流通的只有两种，而且只有一种是你真正持有的域名。

- **付费 .cd（二级）**：yourname.cd，由注册商代销。Site.eu 首年 €50.19、之后 €65.29/年；Instra 注册 $76、续费 $78.49；EuroDNS €129/年。
- **别人母域下的免费名（三级）**：DNSHE 在 cc.cd、bot.cd、l.cd 下放名字，freedns.my 转售同一批母域，别处还有 ee.cd、zz.cd。你拿到的是 name.cc.cd，二级域在别人手上。
- **没有官方免费通道**：IANA 记录和注册局公告里都没有免费这一档，公开记录也查不到；当年 Freenom 免费的是 .cf、.ga、.gq、.ml、.tk，从来没有 .cd。
- **价格差就是答案**：真 .cd 一年几十到上百欧元，免费平台不可能替你掏这笔钱——它掏的是自己那个母域的续费，哪天停了，你的名字跟着停。

## 第二步：注册局现在卡在哪

让 .cd 特别难维持的是三件事：公开记录、2017 年那次收权，和注册商现在的做法。

### 记录里缺了核验一个域名最需要的东西

- **没有 WHOIS 服务器，也没有 RDAP 地址**：IANA 的 .cd 记录这两栏都是「-」，没有标准的公开查询入口。
- **委派没有 DNSSEC**：记录标着 Insecure Delegation，解析器无法验证答案是否被劫持或误导。
- **管理方仍写 OCPT**：记录最后更新于 2026-08-04，管理方是 Office Congolais des Postes et Télécommunications，官网指向 nic.cd。
- **新旧名字并存**：技术联系人挂在 OCPT 名下，行政联系人写的是接任的 SCPT；别读成两个注册局在打架。

### 2017 年收权之后，只剩 SCPT 能受理

- nic.cd 公告写明：SCPT（前身 OCPT）「is now the only operator authorized to accept registrations and updates for .CD domain names」。
- 同一份公告以「注册局管理存在违规」为由，取消了 CONIC、Webnet Africa、Mikuba 的合同，注册局服务器收回 SCPT 掌控。
- 公告要求各注册商发邮件申请，重新拿回智能体资格——这就是为什么 .cd 到今天还是人工邮件流程，而不是 API。

### 注册商现在怎么做

- **Domeny.tv**：.cd 页面原文是「not possible to process any .cd registrations, renewals or other transactions」，注册局也没给恢复时间。
- **InterNetX**：只续费存量域名，€68.08/年，明写新注册与转移不可用。
- **EuroDNS**：仍挂 €129/年，注册与续费同价，更新与过户各 €17，注册延迟 1–3 天。
- **Site.eu**：首年 €50.19、续费 €65.29/年，过期后恢复要 €274.59。
- **Instra**：注册 $76、2 天处理，要额外资料。
- **批发层 2017 年就撤了**：据 OquMail 的记录，OpenSRS 当年 10 月以无法保证续费为由，停掉了 .cd 的注册、转移与更新。

## 第三步：渠道断档会怎么砸到你头上

免费子域名能活多久，取决于它上面那个域名；而那个域名正落在 .cd 最难维持的那一边。

1. **续费卡在你看不见的地方**：母域持有人得通过一个手工受理的注册局续费，一旦失败，整棵树的名字同时停止解析。
2. **你查不出问题在哪**：没有 WHOIS 和 RDAP，看不到域名状态，分不清是注册局、注册商还是解析商的问题。
3. **进了 PSL 也不等于安全**：运营方把母域写进公共后缀列表（DNSHE 已把 cc.cd、bot.cd、l.cd 提交进去），换来的只是 Cookie 隔离与证书配额，不是续费保障。
4. **信誉靠邻居攒**：邮件过滤和注册风控看的是母域，一个跟垃圾站共享母域的免费后缀，连坐是迟早的事。

> [!WARNING]
> **原因是管理，不是前线**：刚果（金）东部战事仍在，但注册局在西部首都金沙萨。.cd 的国际渠道时断时续，根子在 2017 年收权、合同纠纷和人工流程；当年 OpenSRS 退出时自己写的理由也是政局动荡。

## 第四步：还能不能用

- **能用**：一次性的测试、回实验室机器的隧道、这周就丢掉的演示，丢了不心疼的场合都行。
- **别用**：正式站、长期 API 入口、绑在自己域名上的邮箱，以及要攒几个月搜索权重和信任的项目。

## 第五步：同样免费，但站得稳一点

如果目的就是给一个在意的小项目弄个免费地址，选由运营方自己维护、并且进了公共后缀列表的后缀：Cloudflare 会把它当独立域名收，NS 委派能用，以后也能搬走。

- **[wwxx.uk 免费二级域名](/d/wwxx-uk-free-subdomain/)**：.wwxx.uk 或 .kk5.uk，邮箱注册不绑卡，每账号 3 个，支持 NS 委派与 DNSSEC，已进 PSL。
- **[FreeDNS 免费域名](/d/freedns-my-free-domains-permanent/)**：16 个后缀免费续期；us.ci、de5.net 已进 PSL，而它转售的 cc.cd、l.cd、bot.cd 正是本文说的 .cd 母域风险。
- **[DigitalPlat FreeDomain](/d/digitalplat-freedomain-dpdns/)**：.dpdns.org 与 .qzz.io 免注册费，可接 Cloudflare。
- **[is-a.dev](/d/is-a-dev-free-subdomain/)**：GitHub 提 PR 申请，维护者审核，能挂 Cloudflare。

## 常见问题

- **有官方的免费 .cd 二级域名吗？**：没有。.cd 是收费国家顶级域，IANA 和注册局都没有免费这一档；免费拿到的都是别人付钱的母域下的三级名。
- **为什么有的注册商不能注册或续费 .cd？**：IANA 记录里没有 WHOIS 和 RDAP，注册局公告说只有 SCPT 能受理、而且要发邮件；Domeny.tv 已全面停办，InterNetX 只续费存量域名。
- **能拿免费 *.cd 建站或绑邮箱吗？**：要长期用的都不行。母域续费一失败，底下子域名一起失效；进了 PSL 也只解决 Cookie 与证书配额，给不了转移和申诉。
- **那用什么替代？**：选有活跃运营方、已进公共后缀列表的免费后缀，能接 Cloudflare、以后能搬走；第五步那几条是我们核过的。

## 提醒与待核实

- **「从没有过官方免费」写不得**：我们没查到任何公开的免费注册记录，但这不等于证明历史上绝对没有。
- **注册局没有停摆**：SCPT 仍在运转，本地经销商通过邮件和注册局平台办事；断档的是国际自动化渠道，不是整个区。
- **价格不含税，且会变**：四家报价是 2026-12-09 页面实读、税前；Instra 与 Site.eu 的续费价和首年价不一样。
- **免费平台的寿命等于运营方的寿命**：cc.cd、l.cd、bot.cd 靠 DNSHE 自己续费，没有人承诺期限。

## 来源与参考

- [IANA .cd 根区记录](https://www.iana.org/domains/root/db/cd)：管理方 OCPT、RDAP 与 WHOIS 空白、无 DNSSEC，2026-08-04 更新。
- [nic.cd 注册局公告](https://mail.nic.cd/conic.cd/)：SCPT 为唯一获准受理 .cd 注册与更新的运营方，CONIC/Webnet Africa/Mikuba 合同被取消。
- [Domeny.tv .cd](https://www.domeny.tv/en/domains/cd)：停办原文，以及注册局没有恢复时间表。
- [InterNetX .cd 知识库](https://help.internetx.com/en/tld/cd/)：只续费存量域名，€68.08/年，2026-09-10 更新。
- [Site.eu .cd](https://site.eu/buy-cd-domain)：首年 €50.19、续费 €65.29、过期后恢复 €274.59、换持有人 €21.39。
- [Instra .cd](https://www.instra.com/en/domain-names/the-democratic-republic-congo/cd-domain-registration/cd)：注册 $76、2 天处理、需额外资料。
- [EuroDNS .cd](https://www.eurodns.com/domain-extensions/cd-domain-registration)：€129 注册与续费，更新与过户 €17，注册延迟 1–3 天。
- [OquMail：刚果（金）免费商务邮箱](https://oqumail.com/blog/free-business-email-in-dr-congo)：2026-11-26，2017 年 OpenSRS 停办与 SCPT 公告。
- [Public Suffix List](https://publicsuffix.org/list/public_suffix_list.dat)：.cd 作为顶级域在列，DNSHE 的 cc.cd、bot.cd、l.cd 在私有段。
- [Events RDC：.cd 管理访谈](https://www.eventsrdc.com/la-gestion-du-cd-cest-en-2017-que-sa-gestion-a-quitte-lafrique-du-sud-pour-etre-geree-par-la-scpt-et-depuis-nous-connaissons-des-problemes-mohamad-ibrahim/)：金沙萨主机商描述 2017 年后只能邮件办理、无管理平台。

## 站内相关

- [wwxx.uk 免费二级域名：.wwxx.uk/.kk5.uk 任选，可接 Cloudflare](/d/wwxx-uk-free-subdomain/)
- [FreeDNS 免费域名：16 个后缀零续费、已进 PSL](/d/freedns-my-free-domains-permanent/)
- [DigitalPlat FreeDomain：.dpdns.org/.qzz.io 免注册费](/d/digitalplat-freedomain-dpdns/)
