# put_logs

构造 LogGroup，批量写入 100 条日志到 CLS。

```bash
cp .env.example .env
make dry-run   # 只打印请求体，不调用
make run       # 填好 .env 且 APPLY=1 时真正写入
```

依赖：`pip install -r requirements.txt`

