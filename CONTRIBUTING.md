# Contributing

欢迎贡献。请遵守以下约束，保证内容能被 AI 和校验脚本正确消费。

## 文档

- 新增文档放在对应 `docs/<编号-目录>/`，英文版放 `en/docs/<同一路径>`。
- front-matter 必须含六字段：

  ```yaml
  ---
  title: 标题
  question: 用户会怎么问这个问题
  outputs: ["读完能产出的东西"]
  official: https://cloud.tencent.com/document/product/614/<id>
  verified: 2026-12-07
  tags: [a, b]
  status: ga
  ---
  ```

- 凭证一律占位符，不写真实值。
- 提交后运行：

  ```bash
  python3 scripts/validate_frontmatter.py
  python3 scripts/build_llms.py
  python3 scripts/check_links.py       # 正文内联链接（跳过代码块）
  python3 scripts/verify_official.py   # official: + api-index.json 漂移检测
  ```

  `build_llms.py` 会生成 `llms.txt` / `llms.en.txt` / `llms-full.txt` /
  `llms-full.en.txt`，这些产物要一并提交，CI 会检查是否与文档同步。

## 示例

- 每个示例四件套：`README.md`、`.env.example`、`Makefile`、源码。
- 默认 dry-run；必须显式 `APPLY=1 make run` 才碰真实资源。
- `make dry-run` 必须在无凭证环境下通过。

## Schema

- 改 `schemas/*.json` 后补充/更新 `schemas/samples/`，保持样例通过校验。

## 同步 API 参考

`docs/api-reference.md`、`en/docs/api-reference.md`、`schemas/api-index.json`
是**生成产物**，来源是官方 API 中心（`/document/api/614/56480`）。研发更新了
官网接口后，仓库不会自动变化，需要重新生成：

```bash
python3 scripts/sync_api.py --descriptions   # 拉取最新接口清单 + 中文名/用途
```

生成后提交即可。CI 会跑 `scripts/verify_official.py` 检测官网文档漂移。


