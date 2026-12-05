# Drive 材料仓落地记录

- 日期时间：2026-12-04 晚（温哥华）
- 事项：五个 AI 的材料仓放 Google Drive——建文件夹、定共享、写规矩、落档
- 结论：五个文件夹已建好并读回核验；共享均为「任何拥有链接的人可查看」（只读）；「AI团队-敏感材料」权限未动（读回仅 owner）

## 文件夹清单（Drive「AI团队」下）

| 文件夹 | 链接 | 共享读回 | 内含 |
|---|---|---|---|
| 豆包材料 | https://drive.google.com/drive/folders/10R9OSdfew3kRHFWstsEWi9ezIJ8N_PQM | anyoneWithLink=reader，allowFileDiscovery=false | README.txt |
| DeepSeek材料 | https://drive.google.com/drive/folders/1PxH3tETIqSF283SJQnzGWoLGW3uOTsSO | anyoneWithLink=reader，allowFileDiscovery=false | README.txt |
| Grok材料 | https://drive.google.com/drive/folders/1lSMAWcvEZyyljj6PfaopH4MCuijCpeCq | anyoneWithLink=reader，allowFileDiscovery=false | README.txt |
| Gemini材料 | https://drive.google.com/drive/folders/1owtFSV6VLW7JZ3qhRiOtmMqzEPiaXSfK | anyoneWithLink=reader，allowFileDiscovery=false | README.txt |
| WorkBuddy材料 | https://drive.google.com/drive/folders/1X0R12Ok4a12SgvGbu8XPrjqBuxKI3oRB | anyoneWithLink=reader，allowFileDiscovery=false | README.txt |

每个 README.txt 三行：本文件夹是谁的材料仓／材料由 Muse 代存／其日志本在 ai-team 库 team-process/work-logs/ 的对应路径。

## 五家 Drive 直读测试结论（2026-12-04 晚实测，测试文件 ai-access-test.txt，暗号校验）

| AI | 结论 | 备注 |
|---|---|---|
| Gemini | 通 | 暗号报对，可点链接直读 |
| Grok 2号 | 通 | 暗号报对，可点链接直读 |
| 豆包 | 不通 | 网页版自称无法访问外部链接；材料由 Muse 喂进其对话 |
| DeepSeek | 不通 | 下载失败，只抓到链接片段；材料由 Muse 喂进其对话 |
| WorkBuddy | 不通 | 沙箱屏蔽 Google 域名，六法皆败：约 10 分钟试了直接下载、网页导出、阅读代理、无头浏览器、IP 直连、DNS-over-HTTPS 六种办法均未拿到文件（drive.google.com、docs.google.com、googleapis 均超时），自述沙箱网络策略屏蔽 Google 核心域名，并明确拒绝编造暗号；材料由 Muse 喂进其会话（网页版账号「恕」，会话 https://www.workbuddy.cn/app/conversation/2129094867577139200） |

## 规矩落点

- AGENTS.md「每人一本工作日志」节末尾新增「材料仓」段：材料仓位置、Muse 代存（用户不手动点）、读取分工、敏感材料只进「AI团队-敏感材料」。
- MEMORY.md「每人一本工作日志」条已补材料仓口径一句。
- 写入通道不变：各 AI 回执带回材料 → Muse 存入其 Drive 文件夹 → 回填日志本指针 → 日志本经 PAT 通道入 ai-team 库。

## 夸克网盘测试（2026-12-04 晚）

测试对象：用户夸克网盘分享链接 https://pan.quark.cn/s/1eb284edc6f1 （文件 1.txt），设备浏览器实测，验豆包与 DeepSeek 能否点链接直读。

| AI | 结论 | 备注 |
|---|---|---|
| 豆包 | 不通 | 它明说没办法打开任何外部分享链接、不能读取链接里的文件——不是墙、不是夸克的问题，是它没有「点链接读文件」这个能力。豆包链接路线彻底关闭 |
| DeepSeek | 不通 | 它打开了分享页、看到文件存在（1.txt，4B），但查看/下载需要登录夸克账号或用客户端，它做不到——卡在夸克的登录墙 |

定版：豆包/DeepSeek 材料维持现行法——Drive 材料仓归档＋由 Muse 把文件喂进其对话，不再试其他网盘的链接路线。

## GitHub 直达链接测试（2026-12-04 晚）

测试对象：ai-team 库 team-process/ai-access-test.txt（暗号芒果-3358，提交 85101007），设备浏览器实测，分别给 GitHub 网页版（blob）链接与 raw 直达链接（raw.githubusercontent.com）。

| AI | 结论 | 备注 |
|---|---|---|
| DeepSeek | 通 | blob 网页版链接打不开；raw 直达链接一次读成，暗号正确 |
| WorkBuddy | 通 | 同样走 raw 直达链接，27 秒读成（它用 curl 抓的），暗号正确 |
| 豆包 | 不通 | blob 与 raw 两种链接各试一次，均被它以通用话术拒绝，未读出——与此前 Drive、夸克测试一致，豆包无任何外部链接读取能力 |

定版分工（材料仓，本节口径取代上节中 DeepSeek 的部分，豆包部分不变）：

- DeepSeek、WorkBuddy：工作材料放 ai-team 仓库，派单附 raw 直达链接，它们自取，Muse 不再上传转接。
- Gemini、Grok：可直读 Drive 链接，照旧。
- 豆包：只能由 Muse 把文件上传进其对话或贴文字。
- Drive 仍是大件与归档仓；仓库是工作材料正本（体积纪律照旧：512MB 警戒线＋项目完结导出清理）。
