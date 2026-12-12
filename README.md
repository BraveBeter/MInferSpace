# MInferSpace

用于管理模型推理性能优化与验证的工作区。新会话接手时，先读 [PROJECT.md](PROJECT.md)（当前基线与项目条件）与 [PLAN.md](PLAN.md)（在途任务状态与接续点）即可掌握现状。

- RSI 优化工作流、前置门禁与阶段交接见 [WORKFLOW.md](WORKFLOW.md)。
- 三层可拆卸装配入口与代理通用底线见 [AGENTS.md](AGENTS.md)。
- 可选外部 Skill 扩展层位于 `.agents/skills/`。
- 项目条件、裁决标准与待结案索引：项目入口见 [PROJECT.md](PROJECT.md)，裁决标准见 [JUDGE.md](JUDGE.md)，待结案任务索引见 [PLAN.md](PLAN.md)。

## 目录职责

| 目录 | 职责 |
| --- | --- |
| [tasks/](tasks/README.md) | 任务正文与历史记录保存 |
| [worktrees/](worktrees/README.md) | 源码 checkout、基线和任务工作副本 |
| [envs/](envs/README.md) · [checkpoints/](checkpoints/README.md) · [datasets/](datasets/README.md) · [configs/](configs/README.md) | 环境定义与快照、固定版本权重与数据、可复用配置 |
| `benchmark-client/` | 独立评测客户端、压测驱动与评分逻辑 |
| [profile-results/](profile-results/README.md) · [benchmark-results/](benchmark-results/README.md) | 性能定位、验证和比较证据 |
| [scripts/](scripts/README.md) · [tmp/](tmp/README.md) | 工作区检查及辅助脚本、可丢弃中间文件 |

## 产物落盘路由

新增或更新工作区内的任何文档、资产与证据时，先按本表确定唯一归属位置，再遵循目标目录 `README.md` 的本地规范：

| 产物类型 | 唯一归属位置 | 维护约束 |
| --- | --- | --- |
| 项目条件、当前基线与晋升历史 | [PROJECT.md](PROJECT.md) | 登记固定项目条件、当前最优基线与基线晋升历史 |
| 裁决标准与晋升阈值 | [JUDGE.md](JUDGE.md) | 定义 `promote` / `hold` / `drop` 门禁与裁决必填依据 |
| 待结案任务索引 | [PLAN.md](PLAN.md) | 仅保留未结案 `OPT` 任务行、状态与接续说明，`done` / `cancelled` 后移出 |
| 单次任务正文与结论 | [tasks/](tasks/README.md) | 按 `tasks/OPT-0001-<名称>/task.md` 建档并长期保留 |
| 源码仓库与工作副本 | [worktrees/](worktrees/README.md) | 主克隆与 `git worktree` 副本及本地登记表 |
| 环境定义、快照与本地环境 | [envs/](envs/README.md) | 分别落盘 `specs/`、`snapshots/`、`runtime/` 并登记 |
| 模型权重与转换产物 | [checkpoints/](checkpoints/README.md) | 按 `<模型名>/<revision>/` 固定版本存放并登记 |
| 评测数据集与预处理版本 | [datasets/](datasets/README.md) | 按 `<数据集>/<revision>/` 存放并保留准备记录 |
| 可复用运行配置 | [configs/](configs/README.md) | 按 `server/`、`benchmark/`、`profile/` 分类并登记 |
| 独立评测客户端与评分脚本 | `benchmark-client/` | 与被测源码解耦的独立评测项目，遵循其自身项目的 `README.md` 与版本约束 |
| 瓶颈剖析证据与分析 | [profile-results/](profile-results/README.md) | 每次采集独立目录，保留 `execution/`、`traces/` 与 `analysis.md` |
| 对照评测证据与比较报告 | [benchmark-results/](benchmark-results/README.md) | 按 `<任务编号>/<UTC时间>-<场景>-<角色>/` 留存原生结果与分析 |
| 工作区检查与运维脚本 | [scripts/](scripts/README.md) | 工作区结构校验脚本及单元测试 |
| 一次性临时文件与中间产物 | [tmp/](tmp/README.md) | 仅存可丢弃内容，需要复现的内容转入正式目录 |
