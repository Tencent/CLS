# topic_crud

日志主题建 / 查 / 改 / 删，使用 `tencentcloud-sdk-python-cls` 真实调用
`CreateTopic` / `DescribeTopics` / `ModifyTopic` / `DeleteTopic`。

默认 dry-run，只打印四步的请求形状，不发请求：

```bash
make dry-run
```

填好 `.env` 后，`CLS_ACTION` 选单步执行：

```bash
cp .env.example .env   # 填真实 SecretId / SecretKey / LogsetId
CLS_ACTION=CreateTopic APPLY=1 make run
CLS_ACTION=DescribeTopics APPLY=1 make run
```

`CLS_ACTION=all` 会一次跑完「建 → 查 → 改 → 删」，自动从返回结果取
`TopicId`，最后删除刚建的资源，不留垃圾：

```bash
CLS_ACTION=all APPLY=1 make run
```

依赖安装：`pip install -r requirements.txt`。

