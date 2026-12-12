---
name: sg-model-optimization
description: Diagnose and improve performance of an existing SGLang or SGLang Omni model path using a reproducible baseline, profiling, and controlled benchmarks.
---

# SG 模型优化

任务建档、工作副本与环境准备、运行前核对与条件冻结规则遵循[工作区工作流](../../../WORKFLOW.md)；本 Skill 专注 SGLang 与 SGLang Omni 性能优化的工程循环。

1. **界定优化场景与基线状态。** 读目标 checkout 的开发说明与 [PROJECT.md](../../../PROJECT.md)，明确待改善场景与性能目标。复用条件一致的已验收基线；缺少可比证据时先测基线，并记录测量波动。
2. **定位瓶颈并提出假设。** 优先检查目标场景的 [profile 证据](../../../profile-results/README.md)，必要时采集，区分观测和假设。选定一个可验证的假设，记录改动范围、预期收益与允许的正确性和质量变化范围。
3. **最小改动与先质量后性能。** 在保持公开行为和输出协议的前提下做最小改动，先跑相关正确性和质量检查，确认功能与精度受控后再测性能。
4. **对照测量与噪声评估。** 用同一评测入口和冻结条件比较基线与候选，评估收益、重复轮次波动、质量覆盖和执行失败；条件不一致时保存差异并按可比条件补测，受阻时如实记录可判断范围。
5. **决定基线去向。** 按实际评测和质量结果记录保留候选、放弃候选或推进基线。执行[共享收尾检查](../../../WORKFLOW.md#收尾检查)。

## 按需参考

使用所选 checkout 的开发文档和工具。构建基准和区分负载时查 [SGLang Benchmark and Profiling 指南](https://github.com/sgl-project/sglang/blob/main/docs/docs/developer_guide/benchmark_and_profiling.mdx)。分析 Omni 的分阶段瓶颈时查 [Omni Profiling Skill](https://github.com/sgl-project/sglang-omni/blob/main/.claude/skills/model-profiling/SKILL.md)。设计对照顺序、估计噪声时可参考[社区优化循环 Skill](https://github.com/sybil-solutions/inference-optimisation-skill/blob/main/skills/inference-optimisation/SKILL.md)。
