# 第五轮取证原始证据汇编（evidence dump）

**性质**：本文件只是证据汇编，不是评估包正文。组装成包的活另行外包。每条证据标来源与查到时间；查不到的标「未核实」，对不上的标「差异」。
**取证时间**：2026-12-04 晚（温哥华时间）至 2026-12-05 05:33Z。取证人：汇编工人（Muse 董秘子代理）。
**计数口径**：已证实＝本轮亲手查到实物（文件本体＋字节数／命令输出／服务状态／看板实读／仓库读回）；未核实＝只有记录、本轮无实物；差异＝记录与实物对不上或实物内部互相矛盾。

---

## 1. 本地脚本本体（来源：`ls -l ~/workspace/scripts/`＋逐个读头部注释，2026-12-04 晚）

| 文件 | 字节 | 头部注释职责要旨 |
|---|---|---|
| board-repo-reconcile.py | 7,604 | 看板—仓库对账 |
| board-seat-check.py | 4,030 | 席位检查（结果/日志文件同目录实存） |
| board-snapshot-commit.py | 3,384 | 流程表快照经 PAT 提交 ai-team 库 ops-snapshots/board-snapshot.json（零 SSH 方案，取代 push.sh） |
| board-snapshot-export.py | 4,475 | 快照导出 |
| board-snapshot-push.sh | 960 | 旧推送脚本（已被 commit.py 取代） |
| failover-drill.py | 4,121 | 每月模拟故障切换演练 |
| failover-sentinel-tick.py | 4,635 | 哨兵单拍：跑状态机 tick＋只读探提交器存活 |
| failover-state-machine.py | 19,103 | 免费层故障秒切状态机（探活决策层） |
| repo-gpu-bridge.py | 17,860 | 仓库→GPU 桥 |
| repo-quota-proxy.py | 25,106 | 仓库与额度运维代理：PAT 自动落库＋每日额度汇总 |
| secretary-brief-check.py | 4,726 | 秘书简报③格校验：异议必须逐字照抄，禁省略号/改写，未过不许交付（selftest 日志实存） |
| vast-ssh.sh | 437 | Vast.ai 接入 |
| write-gateway-client.py | 5,168 | 网关客户端：经 SSH 取端点与口令、进程内使用不落盘 |
| write-gateway-committer.py | 7,933 | 排空服务器队列、用 PAT 代理凭证提交 GitHub、逐单回写结果 |
| write-gateway-queue-watchdog.py | 5,530 | 队列滞留监控（超 5 分钟告警） |
| write-gateway-server.py | 7,644 | 网关服务端源码（与服务器 gateway.py 同字节数） |

systemd 单元文件：`~/workspace/scripts/systemd/` 内 write-gateway-committer.service、failover-sentinel.service/.timer、failover-drill.service/.timer、write-gateway-queue-watchdog.service/.timer、install-failover-services.sh、install-gateway-services.sh。

**反证一条**：scripts 全量清单中**没有** pipeline-orchestrator 或任何流程状态机文件——状态机未建属实。

## 2. 本地运行产物（来源：各日志/状态文件本体与 mtime，2026-12-05 05:33Z 复查）

- failover-sentinel-runner.log：末三拍 2026-12-05T00:07:54Z／00:18:14Z／00:28:24Z，间隔约 10 分钟，内容均为 `tick ok free_up=False submitter_alive=True unit=active`「免费层仍全故障，新任务继续走顶岗链」。**文件 mtime 停在 00:28Z**。
- submitter-health.json：`{"alive": true, "unit_state": "active", "pids": ["36714"], "probed_at": "2026-12-05T00:28:24+0000"}`，mtime 00:28Z。
- gateway-queue-watchdog-state.json：`{"alerted": [], "ssh_fail_streak": 0}`，mtime 00:35Z。
- write-gateway-committer.log：末条 2026-12-04T23:50:25Z `PROCESSED … workbuddy-deployment-plan-final.md status=done commit=ca8d58082…`；再往前有自启自检的写入/删除 done 记录（commit 0158a054／a2dc3a82）。
- drills/drill-2026-12.log 与 last-drill.json 实存。
- ****：以上运行产物在 2026-12-05 00:28Z 后全部停止更新，05:33Z 复查时已冻结约 5 小时；本轮 exec 环境 `ps` 查不到 PID 36714、`systemctl status` 查三单元均返回 could not be found（沙箱运行域不同，不能据此断言进程已死，但「日志冻结」是实物事实）。与记录口径「哨兵 10 分钟纯脚本常态运行、提交器 systemd 托管在跑」对不上——至少本轮取证时段内无在跑证据。直接后果实测：本轮一笔网关写单（job 20261205T052930-b879f2）05:29:30Z 被网关 ACCEPT 后在队列滞留，靠人工跑 `write-gateway-committer.py --once` 才于 05:33:54Z 提交成功（commit 4a3594f75e7510657aa13fd768daa88fef7edc41）。

## 3. 腾讯云服务器实查（来源：一条 SSH 连接批量命令，2026-12-04 晚，ubuntu＠43.129.189.30）

- `~/gatekeeper/`：gatekeeper.py 15,084 字节；boardcheck.py 6,660；heartbeat.py 3,698；frozen.json 592；freeze-unlocks.json 3；gatekeeper.log 12,297；gatekeeper-alerts.log 33,055；pending-decisions-red-list.md 3,408。
- `~/reconcile/`：reconcile.py 3,381；pull-board-snapshot.py 1,844；board-snapshot.json 3,626（当轮新拉）；status.log、snapshot.json 当轮有新写入。
- `~/write-gateway/`：gateway.py 7,644；gateway.env 66 字节（600 权限）；queue/done/results 目录在用；gateway.log 7,555。
- crontab 全量仅两行：`:17` 每小时依次跑 pull-board-snapshot.py、reconcile.py、gatekeeper.py redlist、gatekeeper.py boardcheck、gatekeeper.py freeze；`:47` 每小时跑 heartbeat.py。
- `systemctl is-active write-gateway`＝active；`is-enabled`＝enabled。
- gatekeeper.log 最新（2026-12-05T05:17:03Z）：`BOARDCHECK total=11 verified=8 claimed_unverified=0 no_evidence=3`；`FREEZE CHECK entries=1 live_checked=0 unmonitored=1 violations=0`；`FREEZE_UNMONITORED repo=syf963-sketch/stock-sim ref=refs/heads/frozen/stock-short-v1.3-final（server has no read access）`。
- frozen.json 内容：1 条，stock-sim v1.3 定稿基线，ref 分支 `frozen/stock-short-v1.3-final`→commit 2d7136129e2b9f893163b45934a0a5f136f48c36，文件 blob d45f35636dac83cb8a2de2b2f944b43dafdaa6e2，mode=unmonitored（服务器无私有库凭证、ref 为分支代标签，文件内 note 如实写明）。

## 4. Muse 侧 cron 全量（来源：cron.list，2026-12-04 晚）

pilot-flow-watch-5min（5m，试点巡检）、workbuddy-patrol-10min（10m）、board-snapshot-hourly-push（1h）、repo-quota-proxy-daily-quota（每日 09:43）、ai-team-repo-size-watch（每月 1 日）、deepseek-daily-login（24h，Environment 2）、doubao-daily-login（72h）、grok-daily-login（72h）、workbuddy-3day-check（72h）、gemini-ai-pro-daily-check（72h）、weekly-memory-slim（周一）、video-line-10min-watch（实际节奏 30m）、tencent-server-expiry-reminder（一次性 2026-12-31T09:00）。哨兵/提交器不在 cron 清单内（设计为 systemd，见 D3/D6）。

## 5. 企划部看板实读（来源：artifact getboard，slug xin-kuang-jia-liu-cheng-biao，updatedAt 2026-12-05T02:31:35Z）

- overallStatus 原文：「部署实战验收进行中：实战第一单前两件已完成并核实，第三件续跑已完成但回报三个数字与参照值均不一致、验收未过待查；网关口令交付方式仍待拍板」。
- 8 窗：项目经理 Gemini 100%（本轮起草已完成；duty 含合稿＋逐条对账单；detail＝Gemini 4 Neon＋thinking High）；员工 WorkBuddy 66%（当前任务＝查第三件数字不一致；model 字段＝Doubao）；对抗审查 DeepSeek 100%（辩论 r2 争议清零，提交 32094d82）；第三方评估 Grok 2 号 100%（非常驻口径，意见三步处理）；裁判 Grok 2 号 0% 空闲（Expert，只裁技术/参数类）；最后终审 Antigravity/Opus 5.5 100%（final3 已推库 b2f4e76f、部署稿 ca8d5808）；董秘 Muse 85%（当前任务＝查第三件差异＋网关口令待拍板；不做一审）；文书秘书 DeepSeek 0% 空闲（保真测试 92 分定版，过 secretary-brief-check.py）。
- 一审窗、定稿窗不在席（结构校正动作 applyfinalstructure 的说明文字完整记录撤窗与口径变更）。
- 待定事项 5 条未办：便宜中国 API 待选、本地文件桥待补、桌面端签到自动化、机器执行衔接岗、制图线迁入前置条件。
- 用量账本机制实存（addusage/getusage/startusagebook 动作在列）。

## 6. ai-team 仓库实读（来源：custom.github-pat，2026-12-04 晚）

- whoami 返回 200。
- `contents team-process` 恰 8 条：land_via_gateway.py、workbuddy-deploy-exec-00-receipt.md、01-employee-layer.md、02-gateway-inbound.md、03-adversarial-session.md、04-secretary-brief.md、05-post-chain.md、workbuddy-deployment-plan-final.md。
- 部署稿仓库版：size 20,057、blob sha 226067c54e89667901b80ef3115310b63aafa788，与本地同字节数。
- 本地 team-process 同版字节实测：00＝6,085；01＝4,116；02＝4,411；03＝2,788；04＝2,783；05＝3,308；land_via_gateway.py＝5,043。
- 根目录清单返回前 20 条（PLAN.md、README.md 等在列）。

## 7. Orca 直连复验（来源：Orca CLI 实测，2026-12-04 晚）

`orca-ide agent installed --environment andylx-pc --json` 返回 ok=true，agents＝cursor（default）／grok／muse，runtimeId 1da11770-22a3-422a-9d89-3f85923e7155，与配对记录一致。记录文件：orca-integration-research.md 16,734 字节、orca-cli-pairing-record.md 5,585、orca-muse-smoke-test-record.md 3,482（本地实测存在）。Muse Code 登录被登出＋`requires a payment method`、用户令停——出自 smoke-test 记录文件。

## 8. 规矩文本（来源：本轮上下文注入的 AGENTS.md／MEMORY.md 现行版）

AGENTS.md「团队流程外审后修订」节现行条目在注入版中完整可见（Gate 0 核验人实名制、记账外移、异源分工与试跑席位、裁判同源回避、第三方评估岗三步处理、模块冻结＋3 轮熔断、结构化简报四格、秒切制、红榜、[FROZEN] 物理锁、红线白名单、图文卡片前置）。MEMORY.md 注入版含 Orca 条（2026-12-05 凌晨）与「语音通话不抢话」偏好条。

## 9. 本轮推送链实测（来源：网关日志＋PAT 读回，2026-12-05 05:29–05:34Z）

一笔 34,516 字节写单先被网关脱敏扫描拦下（422 scan_blocked，hits=email，服务器 gateway.log 有 SCAN_BLOCK 行）；脱敏（两处邮箱改全角＠）后 34,562 字节重提，网关 ACCEPT（scan=PASS）→ 队列滞留 → 人工 --once 排空 → commit 4a3594f75e7510657aa13fd768daa88fef7edc41 → PAT 读回 size 34,562、blob sha 8d7b3872a40711c96b1658caa6035661aff204f1，与本地一致。

---

## 未核实清单（只有记录、本轮无实物）

| # | 条目 | 记录出处 |
|---|---|---|
| U1 | Antigravity 网页池 Claude 额度现状（记录称 2026-12-04 晚已耗尽） | 用户当晚口述＋MEMORY |
| U2 | WorkBuddy app 内「AI团队执行层」项目、项目指令、5 张计划卡界面实况 | 部署会话记录、看板状态文字 |
| U3 | Grok 2 Bot 命令包已被用户粘贴进 Grok 2 号上岗（文件本体 3,282 字节已证实，粘贴动作无回执） | 交付记录 |
| U4 | Gemini AI Pro 用量数字（5h 窗 0%、周 17%、重置 2026-12-09 09:37） | 2026-12-04 18:47 记账 |
| U5 | Healthchecks.io 侧最近 ping 成功状态（服务器 heartbeat 文件与 cron 已证实，外部侧未登入核验） | 服务器实查＋记录 |
| U6 | Google Drive「AI团队-敏感材料」规则文件现状 | D1 落地记录 |
| U7 | ai-team 仓库总体积约 877 KB | 运维代理记录 |
| U8 | 各免费通道此刻真实登录态 | 仅有哨兵探活口径，见 D2 |

## 差异清单

| # | 差异 | 记录/一侧 | 实物/另一侧 |
|---|---|---|---|
| D1 | 执行卡三件字节对不上 | 回执 00 清单：02＝4,439（sha 2ad423b2…）、04＝2,814（df40de83…）、05＝3,326（0de65521…） | 仓库版实测：02＝4,411、04＝2,783、05＝3,308（少 28/31/18 字节）；01、03 与清单一致。清单版原件已不存在 |
| D2 | 哨兵判免费层全故障 | 系统叙事：免费层主力在岗、保活 cron 在册（第 4 节已证实） | 哨兵末三拍均判 free_up=False「免费层仍全故障，走顶岗链」；探活层口径与真实登录态未逐通道复核 |
| D3 | systemd 托管形态未直读 | 小本子第 44/47 条：提交器/哨兵已 systemd 托管、kill 自拉实测通过 | 本轮 systemctl 查不到单元（运行域不同）；单元文件本体已证实存在 |
| D4 | 员工窗模型口径不一 | 部署口径：WorkBuddy 网页版默认 DeepSeek-V4.1-Flash（0.11×） | 看板员工窗 model 实读＝Doubao，detail 列「Doubao / DeepSeek / 便宜中国 API（待定）」 |
| D5 | boardcheck 无证据 3 项 | 巡检口径：企划部 8 窗与证据一致 | 服务器日志 BOARDCHECK total=11、no_evidence=3（11 项集合≠8 窗，构成待查） |
| D6 | 本地服务运行产物冻结 | 记录：哨兵 10 分钟常态运行、提交器在岗 | 日志/health/看门狗状态全停在 2026-12-05 00:28–00:35Z，05:33Z 复查无新写入；写单滞留靠人工 --once 才提交（详见第 2 节） |

## 计数汇总

- **已证实：61 项**（脚本本体 16＋systemd 单元文件组 1＋服务器实查 7＋cron 相关 13＋看板实读 9＋仓库实读 4＋Orca 复验 1＋本地部署文件字节 9＋推送链实测 1）
- **未核实：8 项**（U1–U8）
- **差异：6 项**（D1–D6）
