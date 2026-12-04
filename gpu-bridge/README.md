# gpu-bridge — 仓库→GPU 桥任务单区

出图任务单通道（repo-gpu-bridge）。任何岗位把任务单 JSON 放进 `tasks/`，
桥脚本轮询领取、驱动云 GPU 执行、结果存回 `results/` 并写回任务单状态。
设计与进度：`repo-gpu-bridge-build-01.md`（框架目标文件夹）。

## 任务单格式（tasks/<task_id>.json）

| 字段 | 说明 |
|---|---|
| task_id | 唯一 ID，如 `gb-20261204-001` |
| created_at / created_by | 创建时间（UTC ISO）/ 创建者 |
| type | 任务类型，如 `comfyui_generate` |
| dry_run | true=只模拟不真跑；false 才允许真实执行（且需桥以 --execute 启动） |
| status | `pending` → `claimed` → `done` / `failed` |
| claimed_by / claimed_at | 领取者与领取时间（桥写） |
| finished_at | 完成时间（桥写） |
| params | 执行参数：workflow / prompt_summary / seed / count / size 等 |
| result | 结果指针：pointer（仓库路径）/ files / note（桥写） |
| history | 状态变更流水 [{ts, event, by}]（桥追加） |

## 纪律

- dry_run=true 的单子永不触 GPU、不产生费用。
- 真实执行段启用前须另行验收；实例 63708568 未开机时桥不得自行开机。
