# kafka_producer

用 Kafka 协议写入日志。默认 `make dry-run` 只打印构造的消息，不连服务。

```bash
cp .env.example .env
make dry-run
make run   # APPLY=1 时真实发送
```

