# RSeQC 封装测试

`docker/rseqc-smoke` 的七个 runtime mode 分别在 fresh/offline 容器执行：
identity、core、gc、logo、heatmap、edits、resources。`buildtime` 仅做版本/help/import、
依赖检查和极小 BAM 统计，不执行绘图。所有输入均为合成软件测试数据，不是正式科学分析。

`test-resources.py` 只测试固定成员安装契约，用合成文件覆盖校验、锁、幂等、损坏、
空 partial/前缀恢复、禁止覆盖 promotion。它不能替代真实 wrapper 的 bind、信号和权限测试。
`test-discovery.py` 将两个固定 site 路径映射到私有目录，验证发现优先级和失败边界；
不修改真实 site 目录，也不冒称管理员生产部署。实际 backend bind 另行取证。

维护者测试与完整检查表保存在 Hub 的
`docs-for-codex/app-update-evidence/rseqc-5.0.6-r1-20261021.nRtr8d/`。
源码内单元测试通过不等于双架构、三后端或 publish-ready 已通过。
