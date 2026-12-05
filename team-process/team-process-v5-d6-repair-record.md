# D6 修复记录：哨兵＋网关提交器停更约 5 小时（2026-12-05）

## 停因（证据）

- 冻结实测：failover-sentinel-runner.log 末拍 2026-12-05T00:28:24Z；submitter-health.json probed_at 00:28:24Z；gateway-queue-watchdog-state.json mtime 00:35Z；write-gateway-committer.log 末条 2026-12-04T23:50:25Z。此后无新写入（05:33Z 取证复查确认）。
- 本机实查（2026-12-05 05:39Z 修复前）：`systemctl status write-gateway-committer` ＝ could not be found；`systemctl list-units` 无 committer/sentinel/watchdog 任一单元；/etc/systemd/system 内只有平台自带 hatch-* 单元；ps 无相关进程。
- 本机启动实查：当前系统 boot 于 2026-12-05T03:21:14Z，/etc/machine-id birth＝03:21:13Z，journal --list-boots 仅有这一次 boot——即本机是 03:21Z 以全新根文件系统启动的新实例；上一实例约 00:35Z 后停止写入，00:35→03:21 之间无实例在写。
- 单元源文件与重装脚本完好保存在持久卷 ~/workspace/scripts/systemd/（install-gateway-services.sh、install-failover-services.sh 本就是为「VM 替换清掉 /etc」预备的），但新实例启动后没有任何机制触发重装。
- 结论：VM 被替换、新根文件系统不含三单元，哨兵/提交器/队列看门狗随之缺席约 5 小时；期间一笔网关写单（job 20261205T052930-b879f2）滞留队列，靠人工 `write-gateway-committer.py --once` 才提交（commit 4a3594f75e…）。

## 修了什么（不改架构、不用平行机制）

以 root 依次运行既有重装脚本（2026-12-05 05:39–05:40Z）：

1. `install-gateway-services.sh`：write-gateway-committer.service、write-gateway-queue-watchdog.service/.timer 复制进 /etc/systemd/system，daemon-reload，enable --now（提交器 + 队列看门狗定时器）。
2. `install-failover-services.sh`：failover-sentinel.service/.timer、failover-drill.service/.timer 同样安装并 enable --now。

未改任何脚本代码，未新建机制。

## 验收（实物证据）

1. **提交器自动排空**：常驻进程 COMMITTER_START once=False @05:39:55Z（PID 50386）。无害测试写单 id=20261205T054030-572016，05:40:30Z 提交 → 05:40:40Z done，commit f9fd52dc6128f3097d71269f42a542efacc926c2，verified=true；随后删除单 id=20261205T054051-a41d80 → done，commit c38f40c823bf28e8366a9c5039505a4a9825ef72。常驻进程启动后无任何 once=True 运行——队列已自动排空，不再需要人工 --once。
2. **哨兵整周期**：修复后 tick 两拍——05:39:57Z、05:50:22Z（约 10 分钟一拍，与设计一致），failover-state/state.json、submitter-health.json、gateway-queue-watchdog-state.json 时间戳均随之推进至 05:50:22Z；submitter-health 显示 alive=true、unit=active、pid=50386；下一拍排定 06:00:22Z。队列看门狗每分钟一轮在跑（state 持续更新）。
3. **enable 读回**：write-gateway-committer.service＝enabled/active；failover-sentinel.timer＝enabled/active；failover-drill.timer＝enabled/active；write-gateway-queue-watchdog.timer＝enabled/active。

## 未做的实测（如实标注）

- 整机重启实测未做。enable 状态只保证「同一根文件系统重启后自启」；若 VM 再次被替换（新根文件系统），/etc 仍会被清，届时恢复路径＝再跑 ~/workspace/scripts/systemd/install-*.sh 两个脚本（本次即如此恢复）。此缺口不在本单范围内新建机制，仅记录在案，交主对话决定是否纳入开机自检。

## 落库

本文件经写库网关→常驻提交器自动提交 ai-team 库 team-process/（提交号见仓库读回），全程未用人工 --once。
