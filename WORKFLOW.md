# 工作区工作流

本文档定义 MInferSpace 中跨目录的任务生命周期、各层联结契约和共享收尾检查。各目录自身的存放、命名、格式和本地维护规则由对应目录下的 `README.md` 维护；SGLang 与 SGLang Omni 的模型适配和优化工程方法分别见 [sg-model-adaptation](.agents/skills/sg-model-adaptation/SKILL.md) 与 [sg-model-optimization](.agents/skills/sg-model-optimization/SKILL.md)。

## 任务生命周期

1. **入口与建档**
   - 核对或补齐 [PROJECT.md](PROJECT.md) 中的项目条件，确定目标仓库、起点提交、模型版本、环境与验收标准。
   - 按 [tasks/README.md](tasks/README.md) 创建任务正文，并在 [PLAN.md](PLAN.md) 登记未结案任务行。
   - 按任务类型遵循 [sg-model-adaptation](.agents/skills/sg-model-adaptation/SKILL.md) 或 [sg-model-optimization](.agents/skills/sg-model-optimization/SKILL.md) 推进工程细节。
2. **源码、环境与资产准备**
   - 源码通过 [worktrees/README.md](worktrees/README.md) 维护独立工作副本（或在 [PROJECT.md](PROJECT.md) 登记已有 checkout）。候选副本从任务记录的完整起点提交创建；开始前核对远端、实际提交与工作树状态。
   - 环境由 [envs/README.md](envs/README.md) 准备与隔离；环境变更后生成新快照；基线与候选存在依赖冲突或 editable 安装相互影响时使用独立环境。
   - 模型权重、评测数据与可复用配置分别在 [checkpoints/README.md](checkpoints/README.md)、[datasets/README.md](datasets/README.md) 和 [configs/README.md](configs/README.md) 中准备与登记，并在 [PROJECT.md](PROJECT.md) 汇总当前项目入口。
3. **执行与证据留档**
   - 正式运行前核对实际加载的源码路径与完整提交、工作树状态、解释器、环境快照、配置、模型与数据版本及设备分配。
   - 每次运行在对应结果的 `execution/` 目录留存实际命令、工作目录、环境快照引用、实际配置与覆盖参数、输入清单或冻结选样及运行状态；重跑时核对留档副本的路径解析。
   - [profile-results/](profile-results/README.md) 用于定位瓶颈与形成假设；正式性能比较和结论以 [benchmark-results/](benchmark-results/README.md) 中条件冻结的可比评测为依据，并注明相关采集与评测是否采用相同条件。
   - 复现所需的模型、数据、配置、命令、日志或证据及时从 [tmp/](tmp/README.md) 移入正式目录并更新引用。
4. **基线认定、清理与收尾**
   - 基线以可取回的受测提交及对应评测报告为依据，当前基线入口在 [PROJECT.md](PROJECT.md) 登记。
   - 结案前保留受测提交与证据；确认无未保存改动且不再被其他任务或基线引用后，再按 [worktrees/README.md](worktrees/README.md) 清理可回收的工作副本。
   - 完成后执行[收尾检查](#收尾检查)。

## 各层联结关系

| 上游 / 来源层 | 下游 / 消费层 | 联结方式 |
| --- | --- | --- |
| [worktrees/](worktrees/README.md)、[envs/](envs/README.md)、[checkpoints/](checkpoints/README.md)、[datasets/](datasets/README.md)、[configs/](configs/README.md) | [PROJECT.md](PROJECT.md) | 项目入口汇总当前生效的源码 checkout、基线、模型、环境、配置与验证命令 |
| [checkpoints/](checkpoints/README.md)、[datasets/](datasets/README.md) | [configs/](configs/README.md) | 可复用配置显式引用具体固定版本的模型权重与评测数据 |
| [worktrees/](worktrees/README.md)、[envs/](envs/README.md) 快照、[configs/](configs/README.md)、[datasets/](datasets/README.md) | [profile-results/](profile-results/README.md)、[benchmark-results/](benchmark-results/README.md) | 每次运行在 `execution/` 固化实际加载的源码提交、环境快照、生效配置与冻结输入 |
| [profile-results/](profile-results/README.md)、[benchmark-results/](benchmark-results/README.md)、[worktrees/](worktrees/README.md) | [tasks/](tasks/README.md) | 任务正文关联受测工作副本、起点/受测提交以及关键分析与比较报告 |
| [tasks/](tasks/README.md) | [PLAN.md](PLAN.md) | [PLAN.md](PLAN.md) 仅索引未结案任务并链接对应 `task.md`，状态和结论以任务正文为准 |

## 收尾检查

1. 更新任务正文（`tasks/<任务编号>-<名称>/task.md`）中的状态、实际受测提交、验证命令与结果、证据链接、结论和未完成事项；运行失败或中断时保留现有证据。
2. 同步 [PLAN.md](PLAN.md)：将 `done` 和 `cancelled` 的任务移出计划表，保留任务正文。
3. 按对应目录约定登记本次实际新增或变更的工作副本、环境、权重、数据、配置、profile 和 benchmark，并在任务正文中链接对应记录；未采集或未验证的事项如实说明。
4. 更新 [PROJECT.md](PROJECT.md) 指定的适用文档并执行其中声明的适用收尾检查；清理可回收的临时内容或工作副本并更新对应登记。
5. 运行 `python3 scripts/check_workspace.py`（说明见 [scripts/README.md](scripts/README.md#工作区检查)），修复检查发现的问题。
