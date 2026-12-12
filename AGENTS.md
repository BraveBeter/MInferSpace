# MInferSpace 代理约定

本工作区用于 SGLang 与 SGLang Omni 的模型推理性能优化。工作区的三层规范相互解耦，可按需独立挂载或拆卸用于对比实验。

## 可拆卸三层装配

- **工作区声明层**：目录结构、产物落盘路由与项目/裁决/索引规范见 [README.md](README.md)、[PROJECT.md](PROJECT.md)、[JUDGE.md](JUDGE.md)、[PLAN.md](PLAN.md) 及各子目录 `README.md`。
- **优化工作流层**：RSI 四节点状态机、前置门禁与阶段交接遵循 [WORKFLOW.md](WORKFLOW.md)。
- **外部 Skill 层**：按需挂载的社区或领域剖析/优化 Skill 位于 `.agents/skills/`（增删不影响上述两层）。

## 通用底线

- 修改目标源码前先阅读该 checkout 的 `AGENTS.md`、`README.md` 和适用开发文档；目标源码保留独立 Git 历史。
- 文档区分事实、假设、计划与结论；使用相对链接，移动文件时同步更新引用；凭据留在外部环境，文档中只记录变量名。
- 交付前运行 [工作区检查](scripts/README.md#工作区检查)，如实报告实际改动、验证结果与仍待完成的事项。
