# 提交器恢复脚本落实＋实测＋站外报警补齐记录

日期：2026-12-05（UTC 16:45–16:50 执行；温哥华 08:45–08:50）。执行：子代理；验收：Muse。
范围：仅 Muse 云 VM 本机；未动腾讯云服务器，未碰股票线，未给用户发任何通知。

## 一、现状（实测，非推测）

| 项 | 实测状态 |
|---|---|
| write-gateway-committer.service | **unit 不存在**（/etc/systemd/system 被换机清空，install 脚本从未在新机上跑过）；进程不在 |
| 提交器心跳 committer-heartbeat.json | 停在 2026-12-05T09:47:28Z，16:42 哨兵实测 age=24,917 秒（≈6.9 小时）、stale=true |
| 提交器日志 | 最后一条 PROCESSED 08:59:06Z，之后无产出 |
| failover-sentinel（秒切哨兵） | timer active，每 10 分钟一 tick；14:59 tick 已报两条 alert（submitter died / heartbeat stale），但只落本地文件 needs-attention.json，**无站外通道** |
| inbound-gate.service | enabled＋active，gate 心跳新鲜（age 2–18 秒），probe_ok=true |
| 队列看门狗 timer | unit 同样丢失（与提交器一起被换机清掉） |
| 既有恢复件 | scripts/systemd/ 下有 install-gateway-services.sh、install-failover-services.sh、install-inbound-gate-service.sh 三个分立安装脚本，**没有统一恢复入口、从未被编排跑过** |
| Healthchecks 凭据 | 本机全树复核：**无 API key**（与 inbound-gate-resident-build-record.md 第 26 行的既有结论一致）；唯一的 hc-ping 引用是历史文档里「My First Check」的 ping 地址（gatekeeper 用），不是 API key，不能建新 check |

结论：2026-12-05 的 5.2 小时静默断流在本次核查时实际仍在持续（已扩大到 ≈6.9 小时），根因就是恢复脚本从未跑过——本次落实当场终结了这次断流。

## 二、做了什么

1. 新建统一恢复脚本 `~/workspace/scripts/vm-recovery.sh`（持久化）：按序运行三个既有 install 脚本（网关→哨兵→inbound-gate），随后自检五项 unit 均为 active、提交器心跳新鲜（两次采样 age＜120 秒），全程写日志 `~/workspace/scripts/vm-recovery.log`，失败 exit≠0。
2. 运行恢复脚本，提交器等服务全部拉起。
3. 新建提交器站外 ping 腿脚本 `~/workspace/scripts/committer-hc-ping.py`：读哨兵的 submitter-health.json，活着且心跳新鲜→ping 成功 URL，死了或 stale→ping /fail URL；ping URL 未配置时只记 HC_NOT_CONFIGURED 并 exit 0，URL 文件一出现即自动武装。配置位：`~/.config/write-gateway/healthchecks-ping-url`（目录 700）。已 dry-run 实测：输出 HC_NOT_CONFIGURED，exit 0。

## 三、实测（受控停机→恢复）

| 时刻（UTC） | 事件 | 关键数字 |
|---|---|---|
| 16:42:45 | 恢复前哨兵 tick | submitter_alive=False，hb_age=24,917s，stale=True |
| 16:46:50 | 第一次跑 vm-recovery.sh | 三脚本全 OK，五 unit 全 active，心跳 age 1s→20s，exit 0 |
| 16:47:16 | 强制哨兵 tick 验证 | submitter_alive=**True**，unit=active，hb_age=**4s**，stale=False；随后 30 秒内心跳 mtime 推进 22 秒（在推进） |
| 16:47:50 | 受控停机：systemctl stop 提交器 | unit=inactive，心跳冻结，45 秒后 age=61s 且持续增长 |
| 16:48:37 | 再跑 vm-recovery.sh | 全 OK，exit 0 |
| 16:48:58 | 恢复后哨兵探针 | alive=True（新 PID 69783），hb_age=20s，stale=False，心跳 age 首采样 0s |

自愈闭环：**已合上**（停机→跑恢复脚本→服务 active＋心跳推进＋哨兵读到正常，全部实测通过）。

## 四、站外报警验证结果（如实，未冒充通过）

- 提交器专用 Healthchecks check：**未建成**。卡点：建 check 需要 Healthchecks API key 或登录 healthchecks.io 后台操作；本机无 API key（已复核），本执行环境无浏览器。已有的「My First Check」是 gatekeeper 的，按任务单要求不混用。
- 本机侧已就绪：committer-hc-ping.py 落地并 dry-run 通过，只差 ping URL 写入 `~/.config/write-gateway/healthchecks-ping-url` 即武装；建议 check 参数 period 300s、grace 900s，通知只发 Muse 侧、不发用户。
- 断流→down 报警到达实测：**未执行**（check 不存在，无从测）。另注：据 team-process-v5-fix-round2-gatekeeper.md，既有 check 此前也未证实 down 邮件真正到达，HC 通知集成是否武装需在后台一并确认。
- 补完路径（二选一，交主代理/用户）：① 主代理经浏览器在用户 Healthchecks 账号里新建提交器专用 check，把 ping URL 交回存入上述文件，再做一次停机断流实测验证 down＋恢复两封通知到达；② 用户提供 API key（Settings → API Access），由脚本 API 建 check 后同法实测。

## 五、遗留问题

1. 站外报警差最后一步（见第四节），自愈闭环的「站外腿」未合上；本机内的哨兵 alert 仍只落本地文件。
2. vm-recovery.sh 需 root 手动运行；VM 再次更换时仍需有人跑一次（或由开机自检挂载，此项待用户拍板，本次未擅自加）。
3. 本次断流总时长 ≈6.9 小时（09:47–16:47Z）已记入本记录，事故本身建议同步进 pilot 事故日志（归主代理记账）。

用量条目：本任务子代理约 38,000 tokens（查证＋脚本＋实测＋落档估算）。

---

## 站外报警收尾实测（2026-12-05）

时间：2026-12-05 16:59:37Z–17:01:14Z（UTC）／2026-12-05 08:59:37–09:01:14（温哥华 PST，UTC-8）。

专用 check `write-gateway-committer`（Period 5 分钟、Grace 15 分钟、email 集成已分配）建成后，本节补完最后一步：填入 Ping URL 并做断流实测。Ping URL 已填入配置位 `~/.config/write-gateway/healthchecks-ping-url`（全文不落记录），文件权限 600，读回校验：长度 56 字符、域名前缀 hc-ping.com 一致。

实测步骤与结果：

1. **正常 ping**：16:59:37Z 跑 `committer-hc-ping.py`，提交器健康状态 alive=true、心跳 age 0 秒、非 stale，脚本发出成功 ping，日志记 `HC_PING ok HTTP 200`。此前该腿日志为 `HC_NOT_CONFIGURED`（16:49:21Z），配置填入后即自动武装。
2. **断流实测（/fail）**：16:59:40Z 直接对 Ping URL 的 /fail 端点发 POST，返回 **HTTP 200（body OK）**。按 Healthchecks 语义，/fail ping 被接受即把 check 翻为 down 并触发已分配的 email 通知。**卡点如实记**：本机侧只能观察到 /fail 的 HTTP 200 返回码，没有 Healthchecks API key、无法从本机直接读 check 的 down 状态；down 通知邮件是否实际到达邮箱，需主代理从邮箱侧确认，本节不冒充已收到。
3. **恢复**：等待约 90 秒后，17:01:14Z 再跑脚本发成功 ping，日志记 `HC_PING ok HTTP 200`，check 应回到 up。

结论：站外报警腿已合上——配置就位、成功/失败/恢复三段 ping 均被 Healthchecks 以 HTTP 200 接受；唯一未在本机侧闭环验证的是 down 邮件的实际到达（待主代理邮箱侧确认）。红线遵守：未动腾讯云服务器、未动股票线、未给用户发通知、记录与日志均未出现完整 Ping URL。

用量条目：本任务子代理约 9,000 tokens（填配置＋三段实测＋落档估算）。
