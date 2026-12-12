# SG 工作区约定

本工作区管理 SGLang 和 SGLang Omni 的模型适配、优化及验证证据。项目的源码、模型和验证入口见 [PROJECT.md](PROJECT.md)。

- 跨目录的任务生命周期、层间联结和共享收尾检查遵循 [WORKFLOW.md](WORKFLOW.md)。
- 模型接入和能力扩展使用 [sg-model-adaptation](.agents/skills/sg-model-adaptation/SKILL.md)。已有路径的性能改进使用 [sg-model-optimization](.agents/skills/sg-model-optimization/SKILL.md)。
- 修改目标源码前阅读该 checkout 的 `AGENTS.md`、`README.md` 和适用的开发文档。源码保留独立 Git 历史。
- 各目录的 `README.md` 只维护本目录自身的存放、命名和登记约定，目录总览见 [仓库 README](README.md)；待结案任务索引维护在 [PLAN.md](PLAN.md)。
- 文档区分事实、假设、计划和结论。使用相对链接，移动文件时同步引用。凭据留在外部环境，报告中只记录所用变量名。
- 交付前运行 [工作区检查](scripts/README.md#工作区检查)，报告实际改动、验证结果和仍待完成的事项。
