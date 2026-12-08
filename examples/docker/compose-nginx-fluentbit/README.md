# compose-nginx-fluentbit

compose 起 nginx + fluentbit，日志进 CLS（凭证可选，先本地写文件验证）。

```bash
cp .env.example .env
make dry-run   # 离线校验 docker-compose.yml 语法（需 PyYAML）
make run       # docker compose up
```

