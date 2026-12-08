# alarm_crud

告警策略建 / 查 / 改 / 删，使用 `tencentcloud-sdk-python-cls` 真实调用
`CreateAlarm` / `DescribeAlarms` / `ModifyAlarm` / `DeleteAlarm`。

默认 dry-run，只打印请求形状，不发请求：

```bash
make dry-run
```

填好 `.env` 后，`CLS_ACTION` 选单步执行：

```bash
cp .env.example .env   # 填真实 SecretId / SecretKey / TopicId
CLS_ACTION=CreateAlarm APPLY=1 make run
CLS_ACTION=DescribeAlarms APPLY=1 make run
```

`CLS_ACTION=all` 会一次跑完「建 → 查 → 改 → 删」，自动从返回结果取
`AlarmId`，最后删除刚建的策略：

```bash
CLS_ACTION=all APPLY=1 make run
```

注意：真正要收到告警通知，需要先在控制台建「通知渠道组」，把其 ID 填入
`CLS_ALARM_NOTICE_IDS`（多个用逗号分隔）；示例为便于一键清理，默认不绑定
通知组，仅演示策略对象的增删改查。

依赖安装：`pip install -r requirements.txt`。

