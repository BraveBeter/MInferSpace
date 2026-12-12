# MInferSpace

用于管理 SGLang 与 SGLang Omni 模型适配和优化的工作区。

- 跨目录的任务生命周期、层间联结与收尾检查见 [WORKFLOW.md](WORKFLOW.md)。
- 通用工作区约束与代理底线见 [AGENTS.md](AGENTS.md)。
- 场景方法论：模型适配与能力扩展使用 [sg-model-adaptation](.agents/skills/sg-model-adaptation/SKILL.md)，已有推理路径性能改进使用 [sg-model-optimization](.agents/skills/sg-model-optimization/SKILL.md)。
- 项目条件与待结案任务索引：当前项目入口见 [PROJECT.md](PROJECT.md)，待结案任务索引见 [PLAN.md](PLAN.md)。

| 目录 | 职责 |
| --- | --- |
| [tasks/](tasks/README.md) | 任务正文与历史记录保存 |
| [worktrees/](worktrees/README.md) | 源码 checkout、基线和任务工作副本 |
| [envs/](envs/README.md) · [checkpoints/](checkpoints/README.md) · [datasets/](datasets/README.md) · [configs/](configs/README.md) | 环境定义与快照、固定版本权重与数据、可复用配置 |
| [profile-results/](profile-results/README.md) · [benchmark-results/](benchmark-results/README.md) | 性能定位、验证和比较证据 |
| [scripts/](scripts/README.md) · [tmp/](tmp/README.md) | 工作区检查及辅助脚本、可丢弃中间文件 |
