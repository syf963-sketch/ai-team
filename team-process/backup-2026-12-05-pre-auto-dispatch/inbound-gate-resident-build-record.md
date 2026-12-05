# inbound-gate 常驻化建置记录（2026-12-05）

活名：inbound-gate 常驻化；归属方：子代理（落地执行）；两问：①要醒着吗＝是（常驻服务）②读写超 3000 字＝可能超，故外包；组装方＝子代理；记账方＝子代理（回执带用量条目）。

## 一、环境核查（决定机制选型）

- `systemctl --user` 在本 VM 不可用：`Failed to connect to bus: No medium found`，/run/user 不存在。与 2026-12-04《哨兵重构实施日志》第 9 条同一结论。
- 本机既定模式＝**系统级 systemd**：PID 1 = systemd、以 root 运行；单元源文件存 `~/workspace/scripts/systemd/`，副本装 `/etc/systemd/system/`，附重装脚本防 VM 替换丢失（网关、哨兵均同此模式）。
- 故本单按此模式落地，验收①的口径由任务单字面的 `systemctl --user` 改为系统级 `systemctl`，偏差原因如上，如实记录。
- 本次开工时本 VM 刚被平台替换过（uptime 约 1 小时）：/etc 里的旧单元全失，committer、哨兵定时器均不在位（详见第五节顺带发现）。

## 二、建置内容（三层）

### 存活层
- 新增薄守护 `~/workspace/scripts/inbound-gate-daemon.py`（不改 inbound-gate.py 本体与拦截语义）：常驻循环，每 20 秒写心跳、每 5 分钟跑功能自探针、每 60 秒（若已配置）发站外 ping。
- 单元 `~/workspace/scripts/systemd/inbound-gate.service`（源）→ 副本装 `/etc/systemd/system/`：Type=simple、Restart=always、RestartSec=5、WantedBy=multi-user.target、Environment=HOME=<local-home>（见第三节 bug）。
- 重装脚本 `~/workspace/scripts/systemd/install-inbound-gate-service.sh`：VM 替换后以 root 跑一次即恢复（cp 单元＋daemon-reload＋enable --now）。

### 心跳层
- 心跳文件 `~/workspace/scripts/failover-state/gate-heartbeat.json`：{ts（UTC，%Y-%m-%dT%H:%M:%SZ）、pid、probe_ok、probe_at、probe_detail}，临时文件＋os.replace 原子替换，格式与 committer-heartbeat.json 同形。
- 功能自探针（治「活着≠在拦截」）：每 5 分钟以真实 gate CLI 对 100 字合成文件跑 `check --task __gate_selftest__`，要求输出 PASS，随后把该临时任务从 gate-state.json 剪除，不污染生产任务累计。
- 哨兵接入：`failover-sentinel-tick.py` 改前备份为 `failover-sentinel-tick.py.bak-inboundgate-20261205145915`。新增 probe_gate()：心跳年龄按既有 HEARTBEAT_STALE_SECONDS=900 判陈旧，且 probe_ok=False 同样判 not working；结果落 `failover-state/gate-health.json`，failover.log 增 gate_probe 事件行；working 由 True 翻转为假时立 alert「inbound gate guard down or self-probe failing」进 needs-attention.json（payload 增 gate 字段）；撤旗条件增 gate working。其余哨兵逻辑未动。
- 顺带用官方重装脚本 `install-failover-services.sh` 恢复了哨兵＋演练定时器（VM 替换丢失）：failover-sentinel.timer active＋enabled，10 分钟一拍，下拍 15:09:34 UTC。

### 站外腿（未完成，缺料明确）
- 全机搜索结论：本机**没有 Healthchecks API key**（~/workspace 与 ~/.config 全树搜 api/v3、X-Api-Key 零命中）；唯一的 hc-ping 引用在一份历史记录文档里，是既有「My First Check」的 ping 地址，不是 API key，不能用来建新 check。~/write-gateway/queue-alert.env（队列看门狗的 HC_FAIL_URL）在本机不存在（那是另一台机器的配置）。
- daemon 侧通道已建成待激活：把关口专用 check 的 ping URL 写入 `~/.config/inbound-gate/healthchecks-ping-url`（目录已建、权限 700；文件应 600）后，daemon 每轮重读、60 秒内自动开始 ping，无需重启；probe 失败时改 ping URL＋/fail，站外同样能分辨「活着但不拦截」。
- 缺的东西（二选一即可补完）：① 用户在 healthchecks.io 后台为关口新建一个 check（建议 period 300s、grace 900s），把 ping URL 交主代理存入上述文件；② 给一个 Healthchecks API key（Settings → API Access），由我用 API 建。ping URL 未写入本记录、未进任何仓库。

## 三、建置中发现并修复的 bug

- 首启探针失败：systemd root 服务默认 HOME=/root，inbound-gate.py 用 expanduser 解析出 /root/workspace/scripts/gate-state.json → FileNotFoundError。修法两道：单元加 Environment=HOME=<local-home>；daemon 探针子进程显式 pin HOME 为脚本推导的真实 home。修后探针 PASS。

## 四、验收实测（2026-12-05 14:59–15:01 UTC）

1. 服务状态：`systemctl is-active inbound-gate.service` = active；`is-enabled` = enabled（系统级口径，替代 --user，原因见第一节）。
2. 杀进程自拉起：kill -9 主进程 PID 27318 后，新进程 PID 27442 在约 5.3 秒内（含 1 秒轮询粒度，RestartSec=5）被拉起，服务回到 active。
3. 心跳推进：gate-heartbeat.json 时间戳持续推进，实测年龄 7–10 秒（<60 秒达标）；杀进程重启后新 PID 27442 继续写心跳。
4. 哨兵一轮：手动跑 failover-sentinel-tick.py rc=0；gate-health.json = {working: true, heartbeat_age_seconds: 10, heartbeat_stale: false, probe_ok: true}；runner 日志 alerts=[]，关口无误报；failover.log 已落 gate_probe 事件行。
5. 拦截自测（任务名 resident-build-selftest）：4800 字文件 → BLOCKED，原文移入 ~/workspace/quarantine/resident-build-selftest/，工单 ticket-20261205T150052.json 已生成，原路径留隔离提示；400 字文件 → PASS（task_cumulative=400）。拦截语义未变。
6. 站外 check：**未建**。缺 Healthchecks API key（或需用户在后台先建 check 给 ping URL），见第二节站外腿。daemon ping 通道已就绪待激活。

## 五、顺带发现（范围外，未处置）

- 本 VM 替换后网关 bundle 未恢复：write-gateway-committer.service 单元不在 /etc、进程不在、committer-heartbeat.json 已陈旧（哨兵本轮读到 hb_age=18810s）。本轮哨兵 alerts=[] 是因旧状态文件已记其死亡、无状态翻转，并非无故障。恢复脚本现成：~/workspace/scripts/systemd/install-gateway-services.sh，不在本单范围，留主代理处置。

## 六、用量与日志

- 用量条目（约数）：子代理经手约 28,000 字（读 gate/哨兵/committer 相关文件约 17,000 字，写 daemon＋单元＋哨兵补丁＋本记录约 11,000 字），官方账号总量不入账。
- 日志条目：2026-12-05 08:01（温哥华）／inbound-gate 常驻化／三层建成并实测五项通过（服务 active+enabled、自拉起约 5.3 秒、心跳年龄 ≤10 秒、哨兵读到且无误报、4800 字拦截/400 字放行），站外 check 缺 Healthchecks API key 待补／出处：本记录＋~/workspace/scripts/inbound-gate-daemon.py＋failover-state/gate-health.json。

## 七、3 小时健康体检（2026-12-05 11:07 温哥华／18:07 UTC）

建置完成 T＝2026-12-05 08:01 温哥华（服务 ActiveEnter 15:00:47 UTC），体检时已满 3 小时 6 分。

1. 服务：系统级 systemctl（--user 本机不可用，口径见第一节）is-active=active、is-enabled=enabled、Main PID 27442、SubState=running；NRestarts=1，即建置时 kill -9 自拉起实测那一次，T 之后 3 小时内零重启、零失败。
2. 心跳：gate-heartbeat.json 持续推进，体检时 ts=18:07:32Z、年龄 11 秒（复测 18:07:52Z 仍推进），probe_ok=true，达标（<60 秒）。
3. 哨兵：failover.log 近 3 小时 gate_probe 事件自 15:00:58Z 起每约 10 分钟一轮、全 working=true、heartbeat_age 1–18 秒、无关口心跳报警、无误报；14:59:34Z 那一轮 working=false 是建置修复前的一次性记录，不在 T 后窗口内。gate-health.json（17:59:56Z）working=true。
4. 日志：journalctl -u inbound-gate.service 近 3 小时无 error/堆栈，仅启动与那次计划内重启两行；gate-daemon.log 在 T 后无新 PROBE_FAIL（唯一一条 PROBE_FAIL 在 14:59:31Z，为建置中已修复的 HOME bug）。
5. 功能实测（任务名 healthcheck3h-*）：4800 字→BLOCKED、原文移入 quarantine/healthcheck3h-long/、工单 ticket-20261205T180756.json 已生成；400 字→PASS（cumulative=400）；分段 2000＋2000 字→第一段 PASS（cumulative=2000）、第二段 BLOCKED（累计拦截生效）、工单已生成。三项全过。
6. 站外腿：未建成属实——~/.config/inbound-gate/ 为空、无 ping URL 文件，daemon ping 通道待激活；本次未假装查过 Healthchecks。

结论：通畅无 bug（站外腿未建成一项除外，系建置时已明示的缺料，非运行故障）。
