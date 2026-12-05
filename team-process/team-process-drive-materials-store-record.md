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
| WorkBuddy | 待测 | 测试结果未回，测完补记本表 |

## 规矩落点

- AGENTS.md「每人一本工作日志」节末尾新增「材料仓」段：材料仓位置、Muse 代存（用户不手动点）、读取分工、敏感材料只进「AI团队-敏感材料」。
- MEMORY.md「每人一本工作日志」条已补材料仓口径一句。
- 写入通道不变：各 AI 回执带回材料 → Muse 存入其 Drive 文件夹 → 回填日志本指针 → 日志本经 PAT 通道入 ai-team 库。
