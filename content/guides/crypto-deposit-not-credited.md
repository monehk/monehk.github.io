---
title: "加密货币转账未到账：用 TxID 查卡在哪步"
url: crypto-deposit-not-credited
description: "转出显示「已完成」只代表交易发出，对方要等确认数、Memo、网络都对上才入账；先用 TxID 在区块浏览器查，链上失败找转出方，成功未入账找接收方。"
category: bank
deals:
  - coinbase-new-user-bonus
  - binance-lite-vouchers
  - bybit-referral-tasks
  - okx-new-user-bonus
  - gate-us-35-usdt-new-user
date: 2026-12-07
verified: 2026-12-07
draft: false
read_note: "Binance、Kraken、Coinbase 官方帮助页与 ethereum.org、Bitcoin 开发者文档、Bitcoin Core FAQ，2026-12-07 读取；确认数会变，以各平台当前页面为准。"
title_en: "Crypto Transfer Not Credited? Check the TxID"
description_en: "“Completed” only means the transaction left. Find the TxID, read the block explorer, then check confirmations, memo, network and minimum before asking anyone."
answer_en: "A deposit is credited only after the receiving platform's minimum confirmations, which differ by coin and network, and a missing memo or tag, an unsupported network or an amount below the minimum will hold it too. Copy the TxID from the sender's history and read its status, confirmations and address on that network's block explorer before contacting anyone: a failure on chain belongs to the sender, a successful transfer that was not credited belongs to the receiver. Checked 7 December 2026."
read_note_en: "Official Binance, Kraken and Coinbase help pages, ethereum.org, the Bitcoin developer docs and the Bitcoin Core FAQ, read 7 Dec 2026; confirmation counts change, so check each platform's current page."
body_en: |
  The withdrawal page says Completed, but the receiving exchange shows Confirming, or nothing at all. The two sides mean different things: the sender's Completed usually just means it has sent the transaction, while the receiver credits your account only once there are enough confirmations on chain and the address and memo match. Work through the TxID, the block explorer, confirmations, memo or tag, and network and address, in that order.

  ## The short answer: get the TxID, then check the chain

  - **Why**: The receiver credits a deposit only after the minimum confirmations it sets, which differ by coin and network. A missing memo or tag, an unsupported network, an amount under the minimum or wallet maintenance can also stop it. See Steps 3 to 5.
  - **Do first**: Copy the TxID from the sender's withdrawal history and look up its status, confirmations and receiving address on that network's block explorer. See Steps 1 and 2.
  - **Who to contact**: If it failed on chain, contact the sender. If it succeeded but wasn't credited, contact the receiver and use its deposit recovery process. See the FAQ.

  ## Step 1: find the TxID on the sending platform

  ### What a TxID is

  A TxID, or transaction hash, is the unique ID of each on-chain transaction; it shows the sending and receiving addresses, amount, time and confirmations.

  Binance and Kraken both say to get the TxID from the platform you withdrew from when a deposit hasn't arrived.

  ### Where to find it on three platforms

  - **Binance**: Assets > Overview > Transaction History, open the record and follow the TxID link to the network's explorer (Etherscan for ERC20, BscScan for BEP20).
  - **Kraken**: In Kraken Pro, Portfolio > Spot, open the entry under Funding transactions and copy the TxID from the pop-up.
  - **Coinbase**: Under Transactions, pick the asset and transaction and choose View on block explorer; use the explorer for that coin's network.

  ## Step 2: read the status on the block explorer

  These meanings come from Binance's help page examples.

  - **Ethereum / BNB Chain: Fail**: The transaction failed; only the sender or the platform you withdrew from can help, not the receiver.
  - **Dropped & Replaced**: It was replaced by a new transaction with a higher gas fee during congestion; ask the sender for the new TxID.
  - **Success but not credited**: It's done on chain; check with the receiving platform. On Binance, use Self-Service Recovery.
  - **Bitcoin: not fully confirmed**: Check the receiver's minimum confirmations and wait until they're reached.
  - **TRON (TRC20): CONFIRMED + FAIL**: The transaction is on chain but the funds couldn't reach the address; contact the sender. Only SUCCESS means it worked.

  > [!NOTE]
  > **Check the receiving address too**: The receiving address on the explorer must match the deposit address the platform gave you exactly; Kraken's checklist also asks whether you sent to an expired address.

  ## Step 3: are there enough confirmations?

  Confirmations are the blocks added after the one holding your transaction. Each platform sets its own minimum for safety, and the numbers differ and change.

  For pace, Ethereum has a 12-second slot with normally one block per slot (ethereum.org); Bitcoin retargets difficulty so 2,016 blocks take about two weeks, about 10 minutes a block on average (Bitcoin developer docs).

  - **Binance (FAQ updated 19 Dec 2025)**: Its BTC example: the network minimum is 1 confirmation, but Binance requires at least 2 before unlocking the deposit; other coins are shown on the deposit page. An unconfirmed deposit can also affect withdrawals and internal transfers.
  - **Kraken (processing times updated 22 Oct 2026)**: Bitcoin (BTC) 3 confirmations; Litecoin (LTC) 12; TRON (TRX) and USDT on Tron 20 each; Solana and XRP are listed as N/A. The full list is on Kraken's page.

  > [!WARNING]
  > **Go by the receiver's current page**: What matters is the receiver's requirement, not the sender's, and the numbers change; check the receiving platform's deposit page before you send.

  ## Step 4: is the memo or tag right for coins that need one?

  ### Why it's needed

  Coinbase explains that exchanges share one address across customers and use the memo or destination tag to route deposits. Leaving it out or getting it wrong can delay funds or lose them.

  XRP uses a tag; XLM, ATOM, EOS, STX and others use a memo; Binance also lists TON.

  ### What to do when it's missing or wrong

  - **Missing or wrong on Binance**: It won't be credited; apply through Unknown Memo/Tag Recovery with the coin, amount and TxID. Recovered funds go back only to the source address. If you entered the wrong address or memo when withdrawing elsewhere, Binance can't help; contact the sending platform.
  - **Coinbase**: If you used the wrong tag depositing, contact support with the transaction hash and it may be recoverable; if you left it out sending from Coinbase, Coinbase can't retrieve it, so contact the receiver.
  - **Kraken**: XRP, XLM, STX and EOS deposits need the tag or memo.

  ## Step 5: right network, coin and minimum?

  - **Unsupported network**: Binance says deposits of unlisted tokens or over unsupported networks may be lost for good; for significant losses it may help at its discretion, with no guarantee.
  - **Sent to an address not on the platform**: If the address isn't Binance's, it can't help; contact whoever owns the address.
  - **Under the minimum**: Both Binance and Kraken list this as a reason; Binance says deposits below the minimum can't be retrieved.
  - **Wrong coin or maintenance**: Kraken's example is sending LTC to a BTC address. Deposits pause during wallet maintenance; Kraken suggests checking status.kraken.com.

  ## A Bitcoin transaction won't confirm: what RBF is

  Bitcoin Core explains that opt-in Replace-by-Fee lets a transaction be flagged as replaceable so it can be replaced, before it confirms, by one paying a higher fee, which may help it confirm faster.

  It only works for transactions flagged when sent and wallets that support it, and not after confirmation. CPFP is the alternative a recipient can use.

  > [!NOTE]
  > **Withdrawing from an exchange**: Exchange withdrawals are signed and broadcast by the platform; whether you can speed one up isn't stated on their pages (unverified), so contact the sending platform.

  ## FAQ

  - **Where do I find the TxID?**: In the withdrawal history of the sending platform — every withdrawal has a transaction hash you can copy, and the confirmation email usually carries it. Then open the block explorer for that network.
  - **The transaction succeeded on-chain — why is it not credited?**: The receiving exchange waits for its minimum confirmations, which differ by coin and network. A missing memo or tag, an unsupported network or an amount below the minimum also leaves funds stranded.
  - **Do I contact the sender or the receiver?**: For a failed on-chain transfer or a wrong address, the sending platform. For a confirmed transfer that was not credited, the receiver's deposit-recovery process with the TxID and screenshots — one submission each.

  ## Caveats and open questions

  - **Arrival times**: This page gives no average arrival times: they depend on congestion, fees and platform processing, and estimates differ by platform.
  - **Confirmation counts change**: The numbers above reflect the official pages on the dates given; Kraken's page shows no number for Ethereum and some other assets, so they're left out.
  - **Beware of fake support**: Submit recovery requests only through the platform's own site or app, and never share your seed phrase or private keys.

  ## Related on this site

  Check the steps above first when a deposit does not arrive; all five exchanges below have their new-user offers listed on this site, with terms on each entry page.

  - [Coinbase new-user first-purchase BTC reward](/en/d/coinbase-new-user-bonus/)
  - [Binance new-user tasks: up to $1,100 in fee vouchers](/en/d/binance-lite-vouchers/)
  - [Bybit referral tasks: up to 250 USDT each side](/en/d/bybit-referral-tasks/)
  - [OKX new-user bonus, tiered tasks](/en/d/okx-new-user-bonus/)
  - [Gate US new customer: up to 35 USDT in vouchers](/en/d/gate-us-35-usdt-new-user/)

  ## Sources

  - [Why Hasn't My Deposit Been Credited?](https://www.binance.com/en/support/faq/detail/115003736451): Confirmations, networks, memos, minimums and maintenance.
  - [How to Check Cryptocurrency Transaction Status on Blockchain?](https://www.binance.com/en/support/faq/detail/a6f58adc6f5640f8af08aa70a55760f7): Status meanings on Ethereum, BNB Chain, Bitcoin and TRON.
  - [Frequently Asked Questions on Incorrect Deposits](https://www.binance.com/en/support/faq/detail/115003798632): Memo recovery to the source address, wrong deposits and minimums.
  - [Cryptocurrency deposit processing times](https://support.kraken.com/articles/203325283-cryptocurrency-deposit-processing-times): Confirmations by asset and network (updated 22 Oct 2026).
  - [Cryptocurrency deposit is missing](https://support.kraken.com/articles/360001488126-cryptocurrency-deposit-is-missing): The checklist for missing deposits.
  - [How to find a deposit or withdrawal blockchain transaction ID or hash](https://support.kraken.com/articles/9117474833044-how-to-find-a-deposit-or-withdrawal-blockchain-transaction-id-or-hash): Finding the TxID in Kraken Pro.
  - [Destination tags and memos](https://help.coinbase.com/en/coinbase/trading-and-funding/sending-or-receiving-cryptocurrency/destination-tag-memo-faq): Coins needing a tag or memo, and what to do if it's wrong.
  - [What is a transaction hash/hash ID?](https://help.coinbase.com/en/coinbase/getting-started/crypto-education/what-is-a-transaction-hash-hash-id): What a hash shows and where to find it on Coinbase.
  - [Blocks](https://ethereum.org/en/developers/docs/blocks/): The 12-second slot and block time.
  - [Block Chain](https://developer.bitcoin.org/devguide/block_chain.html): Difficulty retargeting every 2,016 blocks, about two weeks.
  - [Opt-in RBF FAQ](https://bitcoincore.org/en/faq/optin_rbf/): What RBF does, its conditions, and CPFP.
---
提币页面写着「已完成」，收款的交易所却显示「确认中」，或者干脆查不到这笔入账。这两边说的其实不是同一件事：转出方的「已完成」一般只表示它已经把交易发出去，接收方要等链上确认数够了、地址和 Memo 对得上，才会记到你的账户里。下面按 TxID、区块浏览器、确认数、Memo/Tag、网络与地址的顺序排查。

## 先说结论：先拿 TxID，再看链上状态

- **为什么**：接收方要等交易达到它规定的最少确认数才入账，每个币种和网络要求不同；漏填 Memo/Tag、选了不支持的网络、低于最低充值额、钱包维护，也都会让钱不入账。见第三至第五步。
- **先做**：在转出平台的提币记录里复制 TxID，到对应网络的区块浏览器查状态、确认数和收款地址。见「第一步」「第二步」。
- **找谁**：链上失败找转出方；链上成功但没入账，找接收方，按它的充值找回流程提交。见「常见问题」。

## 第一步：在转出平台找到 TxID

### TxID 是什么

TxID（交易哈希）是每笔上链交易的唯一编号，可以查到发送和接收地址、金额、时间和确认数。

Binance 和 Kraken 都说明：充值没到账时，到你提币的那个平台查 TxID。

### 三个平台在哪找

- **Binance**：资产 > 总览 > 交易历史，点开这笔记录，TxID 链接会跳到对应网络的区块浏览器（如 ERC20 跳 Etherscan，BEP20 跳 BscScan）。
- **Kraken**：Kraken Pro 的 Portfolio > Spot，在 Funding transactions 里点开这笔，弹窗里可复制 TxID。
- **Coinbase**：在 Transactions 里选中资产和这笔交易，点 View on block explorer；查哈希时要用该币所在网络的浏览器。

## 第二步：在区块浏览器里看懂状态

以下状态含义取自 Binance 帮助页的示例。

- **以太坊 / BNB 链：Fail**：交易失败，只能找发送方或你发起提币的平台，接收方帮不上忙。
- **Dropped & Replaced**：因拥堵被一笔更高 Gas 的新交易替换，向转出方要新的 TxID 再查。
- **Success 但没入账**：链上已完成，到接收平台查；Binance 用户可走自助找回（Self-Service Recovery）。
- **比特币：未完全确认**：看接收方要求的最少确认数，等确认够了再查余额。
- **TRON（TRC20）：CONFIRMED + FAIL**：交易已上链但资金没能记到收款地址，找发送方或转出平台；结果为 SUCCESS 才是成功。

> [!NOTE]
> **顺便核对收款地址**：浏览器上的收款地址要和接收平台给你的充值地址一字不差；Kraken 的排查清单也列了「是否打到了已过期的地址」。

## 第三步：确认数够了没有

确认数指这笔交易所在区块之后又产生了多少个区块。每个平台为安全自定最少确认数，要求不同、也会调整。

出块速度方面，以太坊每 12 秒一个 slot、正常情况下每个 slot 出一个块（ethereum.org）；比特币每 2,016 个区块按约两周调整一次难度，即平均约 10 分钟一个块（Bitcoin 开发者文档）。

- **Binance（FAQ 2025-12-19 更新）**：以 BTC 为例：网络最少 1 个确认，Binance 为安全要求至少 2 个确认才解锁入账；其他币种的要求在充值页面查看。未确认的充值还可能影响提币和账户内划转。
- **Kraken（处理时间页 2026-10-22 更新）**：Bitcoin（BTC）3 个确认；Litecoin（LTC）12 个；TRON（TRX）与 Tron 网络上的 USDT 各 20 个；Solana 与 XRP 标为 N/A。完整列表见 Kraken 页面。

> [!WARNING]
> **以接收平台当前页面为准**：看的是收款那一方的要求，不是转出方的；数字会改，充值前到接收平台的充值页或说明页再看一眼。

## 第四步：需要 Memo/Tag 的币种有没有填对

### 为什么要填

Coinbase 解释：交易所让很多用户共用一个地址，靠 Memo 或 Destination Tag 分到具体账户。漏填或填错会延迟到账，甚至丢失资金。

XRP 用 Tag，XLM、ATOM、EOS、STX 等用 Memo；Binance 还提到 TON。

### 漏填或填错了怎么办

- **Binance 漏填或填错**：不会自动入账，可通过 Unknown Memo/Tag Recovery 申请找回，需填币种、金额和 TxID；找回后只退回原发送地址，不支持改退款地址。若是你在提币时把对方地址或 Memo 填错，Binance 无法协助，要找转出平台。
- **Coinbase**：充值时填错 Tag，联系客服并提供交易哈希，可能可以找回；从 Coinbase 发出时漏填，Coinbase 无法追回，要找接收方。
- **Kraken**：XRP、XLM、STX、EOS 充值须带 Tag/Memo。

## 第五步：网络、币种和最低额度对不对

- **网络不支持**：Binance 写明：充值不在支持列表里的代币或通过不支持的网络，资产可能丢失且无法找回；对大额误充，Binance 可能酌情协助，但不保证成功。
- **打到非本平台地址**：地址不属于 Binance 时它无法协助，只能联系地址所属的平台或持有人。
- **低于最低充值额**：Binance 与 Kraken 都把它列为不入账原因；Binance 说低于最低额的充值无法找回。
- **币种打错、维护中**：Kraken 举例：把 LTC 打到 BTC 地址。钱包维护时充值会暂停，Kraken 建议先看 status.kraken.com。

## 比特币一直未确认：RBF 是什么

Bitcoin Core 的说明：Opt-in RBF（Replace-by-Fee）允许把交易标记为「可替换」，在确认前用付更高手续费的新交易替换它，帮助更快确认。

只有发送时已标记为可替换、且钱包支持的交易才能这样做，一旦确认就不再适用。另一种做法 CPFP 由接收方发起。

> [!NOTE]
> **从交易所提币时**：交易所提币由平台签名广播，你自己能否加速，各平台官方页未写明（待核实），一般要联系转出平台。

## 常见问题

- **TxID 在哪里找？**：在转出平台的提币记录里，每笔都有交易哈希（TxID），点开能复制；交易所提币邮件里一般也带。拿到后再打开对应网络的区块浏览器。
- **链上成功了为什么还没到账？**：接收方要等达到它规定的最少确认数才入账，每个币种和网络要求不同；漏填 Memo/Tag、选了不支持的网络、低于最低充值额都会让钱停在半路。
- **该找转出方还是接收方？**：链上失败、地址写错找转出方；链上成功但没入账找接收方，按它的充值找回流程提交 TxID 与截图，两边都别重复提交。

## 提醒与待核实

- **到账时间**：本文不给平均到账时间：它取决于网络拥堵、手续费和平台处理，各家估算口径不同。
- **确认数会变**：上面的数字只代表所注日期的官方页面；Kraken 以太坊等资产的确认数在页面上未显示具体数字，本文不写。
- **谨防冒充客服**：只通过平台官网或 App 内的入口提交找回申请，不要把助记词或私钥交给任何人。

## 站内相关

入金没到账时先按上面的步骤查；下面这五家交易所的新客奖励本站都有收录，条款与门槛见各自详情页。

- [Coinbase 新用户首购随机 BTC 奖励](/d/coinbase-new-user-bonus/)
- [Binance 新手任务：最高 $1,100 手续费券](/d/binance-lite-vouchers/)
- [Bybit 推荐任务：双方各得最高 250 USDT](/d/bybit-referral-tasks/)
- [OKX 新用户礼包（分档任务制）](/d/okx-new-user-bonus/)
- [Gate US 新客：最多领 35 USDT 券](/d/gate-us-35-usdt-new-user/)

## 来源与参考

- [Why Hasn't My Deposit Been Credited?](https://www.binance.com/en/support/faq/detail/115003736451)：确认数、网络、Memo、最低额与维护五种原因。
- [How to Check Cryptocurrency Transaction Status on Blockchain?](https://www.binance.com/en/support/faq/detail/a6f58adc6f5640f8af08aa70a55760f7)：以太坊、BNB 链、比特币、TRON 的状态含义。
- [Frequently Asked Questions on Incorrect Deposits](https://www.binance.com/en/support/faq/detail/115003798632)：Memo 找回只退原地址、误充与最低额。
- [Cryptocurrency deposit processing times](https://support.kraken.com/articles/203325283-cryptocurrency-deposit-processing-times)：各资产与网络的确认要求（2026-10-22 更新）。
- [Cryptocurrency deposit is missing](https://support.kraken.com/articles/360001488126-cryptocurrency-deposit-is-missing)：充值不到账的排查清单。
- [How to find a deposit or withdrawal blockchain transaction ID or hash](https://support.kraken.com/articles/9117474833044-how-to-find-a-deposit-or-withdrawal-blockchain-transaction-id-or-hash)：在 Kraken Pro 里找 TxID。
- [Destination tags and memos](https://help.coinbase.com/en/coinbase/trading-and-funding/sending-or-receiving-cryptocurrency/destination-tag-memo-faq)：需要 Tag/Memo 的币种与填错后的处理。
- [What is a transaction hash/hash ID?](https://help.coinbase.com/en/coinbase/getting-started/crypto-education/what-is-a-transaction-hash-hash-id)：交易哈希能查什么、在 Coinbase 哪里看。
- [Blocks](https://ethereum.org/en/developers/docs/blocks/)：12 秒 slot 与出块时间。
- [Block Chain](https://developer.bitcoin.org/devguide/block_chain.html)：每 2,016 个区块约两周的难度调整。
- [Opt-in RBF FAQ](https://bitcoincore.org/en/faq/optin_rbf/)：RBF 的作用、前提与 CPFP。
