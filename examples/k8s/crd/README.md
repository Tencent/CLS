# crd

自建 K8s 的 `LogConfig` CRD 最小示例（机器组在控制台/安装流程里关联，不属于
`LogConfig` CRD 的 spec）。

```bash
make dry-run   # 离线校验 YAML 语法（需 PyYAML：pip install pyyaml）
make run       # kubectl apply 到真实集群
```

