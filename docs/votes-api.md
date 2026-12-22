# 赞 / 踩接口契约（schema 1，2026-11-21 冻结）

本站的票数由 Google Apps Script（GAS）Web App 记录，前端只读一次票数、只做本卡乐观更新；
**页面顺序只在构建时决定，前端永不重排**。二期迁到自购 VPS 时只换 `base`，其余不动。

> 2026-12-06 起线上跑的是 `vote-guard-2`（GAS v4）。相对初版：投票要过上线清单白名单、
> 限流按「突发 / 每日 / 单条」分层、每种拒绝都有可区分的错误码，另加 `?r=health` 自检。
> schema 版本仍是 `1`，字段与地址都没变，旧前端照常工作。

- `base`：`https://script.google.com/macros/s/AKfycbytBigdTS4LTwtRh6K_jiTPXHOf-6MvljhVuYFDZ9VLfUuTmzgNqNATK_oX2UELJzCJTg/exec`
  （与投稿弹窗同一个 `/exec`；GAS 只有一个地址，用 `?r=` 与 body 里的 `type` 区分。）

## 1. 读票数

```
GET {base}?r=votes
```

```json
{
  "schema": 1,
  "generated_at": "2026-11-21T09:12:33.123Z",
  "items": { "dito-esim-cloud-number-63": [12, 1], "<id>": [up, down] }
}
```

- `items` 只包含已经有票的条目；没有票的 id 不出现，前端按 `0` 处理。
- `generated_at` 一律 UTC ISO 8601。
- 中英文共用同一份票数（`lang` 只记录，不拆分计数）。
- 允许滞后：GAS 的 Properties 读取不保证强一致，前端显示的是快照。

## 2. 投票 / 改票 / 撤销

```
POST {base}
Content-Type: text/plain;charset=utf-8
```

```json
{"schema":1,"type":"vote","id":"dito-esim-cloud-number-63","vid":"9f2c…（32 位小写 hex）","v":1,"reason":"none","lang":"zh"}
```

| 字段 | 取值 |
|---|---|
| `schema` | 固定 `1` |
| `type` | 固定 `"vote"`（投稿走原来的 form-urlencoded，不带这个字段） |
| `id` | 优惠 id，`^[a-z0-9][a-z0-9-]{0,63}$` |
| `vid` | 随机浏览器 ID，32 位小写 hex，不含任何个人信息 |
| `v` | `1` 赞 / `-1` 踩 / `0` 撤销本机此前的投票 |
| `reason` | `none` / `claimed`（已领到）/ `useless`（没用）/ `expired`（已失效）/ `inaccurate`（信息不准） |
| `lang` | `zh` 或 `en`，只记录来源语言 |

成功返回：

```json
{"ok": true, "up": 12, "down": 1}
```

成功还有两种「没动计数」的变体，前端照常采用返回的 `up` / `down` 即可：

```json
{"ok": true, "up": 12, "down": 1, "noop": true}
{"ok": true, "up": 12, "down": 1, "reason_changed": true}
```

- `noop`：这一票与服务端已有的记录完全一样（重复点击、网络重试）。不写库、不计数、也不占限流额度。
- `reason_changed`：票没变（赞还是赞、踩还是踩），只换了 `reason`（例如先点踩、再选「已失效」）。
  只更新记录与日志，`up` / `down` 原样返回。

失败返回：`{"ok": false, "error": "code"}`。投票的 `code` 全集：

| `code` | 含义 |
|---|---|
| `bad_body` | body 不是合法 JSON，或 `schema` 不是 `1` |
| `bad_id` | `id` 不匹配 `^[a-z0-9][a-z0-9-]{0,63}$`（服务端会把 `id` 转小写再校验） |
| `bad_vid` | `vid` 不是 32 位小写 hex |
| `bad_vote` | `v` 不是 `1` / `-1` / `0` |
| `bad_reason` | `reason` 不在封闭枚举里 |
| `vote_paused` | 站点清单拉不到或为空，投票整体暂停（见第 3 节） |
| `unknown_id` | `id` 不在上线清单里，也从没有过票 |
| `busy` | 拿不到服务端锁（并发写），前端按可重试处理 |
| `rate_limited` | 突发限流：单个 `vid` 10 分钟超 20 次 / 全场 10 分钟超 120 次 / 同一 `vid` 对同一 `id` 当天超 6 次 |
| `daily_limit` | 全场当天「生效」的投票已达上限（1500 次） |
| `id_rate_limited` | 单条优惠当天生效投票已达上限（80 次），挡集中刷某一条的排名 |
| `write_failed` | 存储写入异常（属性 / 表格） |

前端只有 `rate_limited` / `id_rate_limited` / `daily_limit` 会提示「投票太频繁」，
其余失败照旧静默回滚（见 `assets/js/votes.js` 的 `LIMIT_CODES`）。

规则：

- 一个 `(id, vid)` 只有最后一票有效；改票只改计数，不重复累加。
- 点踩后不选原因也已经算一票踩（`reason: "none"`）；选了原因就是同一票换 reason（返回 `reason_changed`）。
- 点「已领到」是赞的 reason，不单独计数。
- 服务端对每个 `vid`、每个 `id`、全场各有一层限流，不信任前端（数值见上表 `rate_limited` / `daily_limit` / `id_rate_limited`）。
- 投票只在「生效」的那一次占额度：`noop` 不计数；`reason_changed` 只算突发限流，不算每日额度。
- 属性占用每 50 次生效投票顺手体检一次，超软上限先淘汰旧日志，不动票数。
- **原因字段叫 `reason`，不叫 `type`**——`type` 已用于区分投稿 / 投票。

## 3. 上线清单（白名单）

投票只收「当前在架」的 id：

- GAS 每天（定时器）从 `https://bricksub.com/data/deal-ids.json` 拉一次 id 清单
  （构建产物，形如 `{"schema":1,"count":633,"generated_at":"…","ids":["aa-bb",…]}`），
  按块（每块 ≤ 8 KB）存进脚本属性 `ids_0…ids_n`，元信息存 `ids_meta`。
- `deal-ids.json` 拉不到才退回 `data/deals.json`（完整条目，约 2.4 MB）。两处都拉不到 → 投票返回 `vote_paused`，
  不会放宽成「格式对就收」。
- 少于 100 个 id 视为拉错（错误页 / 空文件），不覆盖旧清单。
- 清单超过 7 天没换，下一次投票请求会顺手补拉；补拉失败后 6 小时内不再重试，别拖慢正常投票。
- 不在清单里的 id 返回 `unknown_id`；但历史上已经有票的老条目不追溯清零，仍可改票 / 撤销。

## 4. 自检

```
GET {base}?r=health
```

```json
{
  "ok": true,
  "schema": 1,
  "script_version": "vote-guard-2.2026-12-06",
  "setup_at": "2026-12-06T07:02:14.000Z",
  "ids": { "count": 633, "fetched_at": "2026-12-06T07:02:20.000Z", "source": "/data/deal-ids.json", "stale": false },
  "sheet": true,
  "properties": { "keys": 812, "bytes": 41230, "soft_limit": 350000, "pct": 12 }
}
```

- `ids.stale`：清单超过一天半没换（正常应每天一换）。`ids.count` 少于 100 时投票已经进入 `vote_paused`。
- `sheet`：日志 / 投票记录表格是否已建好可用（`false` 时会退回脚本属性存储）。
- 不含任何密钥；部署后用一条 URL 就能判断成功与否。

## 5. 投稿（同一个 `/exec`）

表单串走同一个 `/exec`（`type` 不是 `vote` 就按投稿处理）：
`name`、`url`、`region`、`notes`、`lang`、`hp_x7`（蜜罐）、`elapsed_ms`（页面停留时长）。

失败返回同样是 `{"ok": false, "error": "code"}`：

| `code` | 含义 |
|---|---|
| `too_fast` | `elapsed_ms` 缺省或少于 1500 ms（客户端自报，只当软信号） |
| `missing_fields` | `name` 或 `url` 为空 |
| `busy` | 拿不到服务端锁 |
| `rate_limited` | 全场每分钟超过 6 条 |
| `mail_quota` | `MailApp` 当天额度已用完 |
| `send_failed` | 发信抛错（可立即重试） |

- 蜜罐 `hp_x7` 非空：直接回 `{"ok": true}` 丢弃，不给机器人反馈。
- 同一链接 30 分钟内重复：回 `{"ok": true, "dup": true}`，不再发第二封邮件。

## 6. 导出（给定时任务用，不公开）

```
GET {base}?r=export&token=<EXPORT_TOKEN>
```

返回纯文本，一行一个事件，字段顺序固定：

```
[ts_utc_iso, id, vid, v, reason, lang, schema]
```

例：`["2026-11-21T09:12:33.123Z","dito-esim-cloud-number-63","9f2c…","1","none","zh",1]`

只导「真正改了票」的事件：`reason_change` 与投稿事件留在表里给作者看（`noop` 根本不记事件），都不进导出。

`EXPORT_TOKEN` 只存在 GAS 脚本属性里，不写进仓库；构建任务把导出结果去重后写入
`data/votes_snapshot.json`，构建只读这份快照。令牌不对返回 `{"ok": false, "error": "forbidden"}`。

## 7. 存储（GAS 侧，vote-guard-2）

- 票数计数留在 `PropertiesService.getScriptProperties()`：**每条优惠一个 `v:<id>` 键**（值 `{"u":12,"d":1}`），
  只随清单条数增长，绝不把全站塞进一个键。
- 「谁给哪条投过什么」与事件流放进一张 Google Sheet（`votes` / `events` 两张表，自动建、自动裁）：
  投票记录保留 45 天、事件表最多 2 万行，属性不再被无限写满。表格不可用时才退回属性 `p:<id>:<vid>`（降级，二选一）。
- 每日计数用属性 `c:<日期>` / `c:<日期>:<id>`，每天换键。
- 属性占用守卫：超过软上限（350 KB，属性总额约 500 KB）按「旧日志块（留最新 2 块）→ 过期计数器 → 降级记录」
  淘汰；清单 `ids_*` 与票数 `v:*` 永不动。
- 计数在 `LockService` 锁内读改写；突发限流用 `CacheService`。
- 旧版属性日志 `log_0…` 只读兼容导出，不再追加。

## 8. 两期之间不能改的约定

1. `deal id` 永不改名（票数、详情页 URL、内链都以它为键）。
2. 日志是只追加的事件流，计数只是缓存。
3. `vid` 是随机浏览器 ID，不含个人信息。
4. `reason` 是封闭枚举 + schema 版本号，只能新增、不能改旧值含义。
5. 中英文共享同一份票数。
6. `GET` 从第一天就带 `schema` 与 `generated_at`。
7. 排序只在构建时做。
8. 时间一律 UTC ISO。
