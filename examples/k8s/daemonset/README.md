# daemonset

LogListener DaemonSet + ConfigMap 全量 YAML。

```bash
make dry-run   # 离线校验 YAML 语法（需 PyYAML：pip install pyyaml）
make run       # kubectl apply 到真实集群
```

