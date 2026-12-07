# 腾讯云 CLS 对外仓库 · 构建计划

> 仓库：`git.woa.com/echoosong/CLS`（工蜂）
> 对外建议仓库名：`tencentcloud-cls`（GitHub / 对外镜像）
> 计划版本：v1.0 · 2026-12-07
> 状态：待评审，评审通过后按 P0 → P3 分期落地

---

## 0. 一句话结论

这个仓库**不是官网文档的镜像**，而是一份「**给 AI 读的 CLS 使用手册 + 可运行代码库**」：
官网负责"完整与权威"，仓库负责"能被 Agent 一次性读懂、能立刻跑起来、能自查对不对"。

- 规模控制：官网约 700+ 篇 → 仓库精选 **46 篇**（不含 API 参考，API 只做速查表）。
- 每篇必须能被单独喂给模型：自包含、有输入输出、有官网原文链接。
- 每个能力必须有**能跑起来的示例**，这是官网最缺、也是本仓库最大增量。

---

## 1. 定位与目标读者

### 1.1 三类读者及其诉求

| 读者 | 占比 | 进来第一件事 | 仓库要满足 |
|---|---|---|---|
| AI Agent / Coding Assistant | 主 | 读 `llms.txt` → 找到 `docs/20-search/cql.md` → 直接产出查询语句 | 结构化、机器可解析、无歧义、有反例 |
| 开发者 | 次 | 找一个能跑的示例，改改就用 | `examples/` 三步跑通，`.env.example` 齐全 |
| 评估者 / 客户技术选型 | 少量 | 3 分钟判断"这东西能不能干我的活" | 能力地图 + 成本模型 + 与竞品差异 |

### 1.2 与官网文档平台的分工

| 维度 | 官网文档平台 | 本仓库 |
|---|---|---|
| 定位 | 权威、完整、合规、可被搜索引擎收录 | 可被 AI 消费、可执行、可验证 |
| 粒度 | 一个操作一篇，篇幅服从截图 | 一个"任务"一篇，篇幅服从"能否一次说清" |
| 代码 | 片段，常省略上下文 | 完整可运行工程 + 预期输出 |
| 更新节奏 | 跟版本走，滞后 | 跟能力走，`verified` 字段标注核验日期 |
| 机器可读 | HTML，正文混排 | Markdown + front-matter + JSON Schema |
| 交互 | 控制台点击步骤 | CLI / SDK / IaC / MCP 四种方式并给 |

**结论：仓库不替代官网，仓库是官网的"AI 接口层"。**

### 1.3 成功标准（可量化）

| 指标 | 目标 |
|---|---|
| `llms.txt` 覆盖率 | 100% 的 `docs/**/*.md` 都在索引里 |
| 死链 | 0（CI 阻断） |
| 示例可运行率 | 100%（无凭证走 dry-run，有凭证每周跑一次真实回归） |
| 单篇自包含度 | 随机抽 10 篇，脱离官网可独立完成操作 ≥ 9 篇 |
| AI 首答准确率 | 用 20 条真实问题做回归，仓库上下文下答对 ≥ 17 条 |

---

## 2. 版权与合规（按已确认口径）

### 2.1 内容生产三原则

1. **改写，不搬运**：所有正文由我们重写，不整段复制官网。
2. **短引用可保留**：单段 ≤ 200 字的技术定义、字段表、错误码原文可引用，必须标 `source:`。
3. **回链原文**：每篇 front-matter 必带 `official:`，正文关键结论后附"详见官网 xxx"。

### 2.2 许可

| 范围 | 许可 | 文件 |
|---|---|---|
| 文档（`docs/`、`*.md`） | CC BY 4.0 | `LICENSE-docs` |
| 代码（`examples/`、`scripts/`、`schemas/`） | Apache-2.0 | `LICENSE` |
| 根 README 中说明双许可 | — | `README.md` 底部 License 段 |

### 2.3 合规材料

- `NOTICE`：列出引用的官网文档清单（标题 + URL + 引用范围）。
- `SECURITY.md`：漏洞上报渠道、**禁止提交真实 SecretId/SecretKey/UIN**。
- `CONTRIBUTING.md`：新增文档必须带 front-matter 六字段；新增示例必须带 `make run`。
- 开源审批：走 OSS 平台（同 AgentObs 流程），**审批通过前仓库保持私有**。
- 对外发布前置检查见 §13。

### 2.4 密钥与示例数据

统一占位符，永不写真实值：

```
<SecretId>  <SecretKey>  <UIN>  <Region>  <LogsetId>  <TopicId>
```

---

## 3. 仓库命名

| 项 | 值 |
|---|---|
| 工蜂仓库 | `echoosong/CLS`（已建，空仓库） |
| 对外展示名 | `tencentcloud-cls` |
| README 标题 | `腾讯云 CLS · 日志服务` / `Tencent Cloud CLS` |
| 包名（示例用） | `github.com/tencentcloud/tencentcloud-cls-examples`（示例内 import 用） |

> 说明：工蜂路径保持 `CLS` 不动，避免改 remote；对外镜像时仓库名用 `tencentcloud-cls`，README 中两者都提一次即可。

---

## 4. 顶层目录树

```
CLS/
├── README.md                      # 中文主入口（默认）
├── README.en.md                   # 英文入口
├── AGENTS.md                      # AI 路由规则：问题 → 该读哪个文件
├── llms.txt                       # 精简索引（≤ 100 行，给模型先读）
├── llms-full.txt                  # 全量拼接（构建产物，勿手改）
├── BUILD-PLAN.md                  # 本文件
├── LICENSE                        # Apache-2.0（代码）
├── LICENSE-docs                   # CC BY 4.0（文档）
├── NOTICE
├── CONTRIBUTING.md
├── SECURITY.md
├── CHANGELOG.md                   # 跟官网能力变更，不跟文档措辞变更
├── .github/workflows/             # 或 .gongfeng-ci.yml，见 §8
│
├── docs/
│   ├── 00-start/                  # 5 篇：这是什么、能干什么、5 分钟跑通
│   ├── 10-ingest/                 # 14 篇：怎么把日志送进来
│   ├── 20-search/                 # 6 篇：怎么查（CQL / SQL / 配方）
│   ├── 30-process/                # 2 篇：怎么加工
│   ├── 40-deliver/                # 5 篇：怎么送出去
│   ├── 50-observe/                # 4 篇：怎么看板告警
│   ├── 60-ai/                     # 4 篇：怎么让 AI 用
│   ├── 90-ops/                    # 5 篇：配额、计费、权限、排障
│   └── api-cheatsheet.md          # API 速查（不搬 286 篇 API 文档）
│
├── examples/
│   ├── python/                    # 6 个
│   ├── go/                        # 3 个
│   ├── node/                      # 2 个
│   ├── java/                      # 2 个
│   ├── k8s/                       # 2 个
│   └── docker/                    # 2 个
│
├── schemas/
│   ├── topic.json
│   ├── index.json
│   ├── alarm-policy.json
│   ├── crd-cls.yaml
│   ├── loglistener-config.json
│   └── samples/                   # 每 schema 一份可校验样例
│
└── scripts/
    ├── check_links.py
    ├── validate_frontmatter.py
    ├── build_llms.py
    ├── verify_official.py         # 官网漂移检测
    └── run_examples.py
```

合计 **46 篇文档 + 17 个示例工程 + 5 份 schema + 5 个脚本**。

---

## 5. 逐目录内容规格

> 下表每行 = 一个文件。`官网` 列是 front-matter `official:` 的取值（ID 以 P0 阶段 `verify_official.py` 实测为准，表中标注 `待核` 的必须复核）。

### 5.1 根目录文件

| 文件 | 内容 | 长度 |
|---|---|---|
| `README.md` | 一句话定义 → 能力六宫格 → 5 分钟最快上手（3 条命令）→ 目录导航表 → 适用场景 → 与开源方案差异 → 许可 | 150 行内 |
| `README.en.md` | 同上英文版，术语表对照 | 150 行内 |
| `AGENTS.md` | "如果你在回答 CLS 相关问题，先读这里"：意图路由表（20 条常见意图 → 文件路径）、禁止事项（不要臆造字段名）、字段权威来源（`schemas/`） | 120 行 |
| `llms.txt` | 标题 + 一句话 + 树状索引（每条：路径 — 回答什么问题 — 关键词），由 `build_llms.py` 生成 | ≤ 100 行 |
| `llms-full.txt` | 全部 docs 正文拼接，供一次性塞进长上下文 | 自动生成 |
| `CHANGELOG.md` | `## 2026-12` 格式，只记"能力变化/新增示例/字段变更" | 滚动 |

### 5.2 `docs/00-start/`

| 文件 | 回答的问题 | 必须包含 | 官网 |
|---|---|---|---|
| `what-is-cls.md` | CLS 到底是什么 | 一句话定义；它管的四件事（采集/存储/检索分析/投递告警）；**不做什么**（不是 APM、不是 BI）；三类典型用户场景各 1 段 | 产品概述 `614/11254` |
| `capability-map.md` | 它能干哪些活 | Mermaid 能力全景图（7 大块）；每块 → 对应 docs 目录；每块标注"已 GA / 邀测 / 不支持" | 产品优势 `614/11265` |
| `concepts.md` | 那些名词是什么关系 | 日志集 / 日志主题 / 分区 / 索引 / 机器组 / 采集配置 / 投递任务 / 告警策略 的 ER 图；**一张表：名词 / 一句话定义 / 是否必填 / 常见误解** | 基本概念 `614/35675`（待核） |
| `quickstart-5min.md` | 我现在就想看到一条日志 | 控制台 8 步（含每步截图占位 `![step](assets/...)`）；结束条件"检索到 1 条"；失败兜底 → 指向 `90-ops/troubleshooting.md` | 快速体验 `614/64538` |
| `pricing-model.md` | 会不会很贵 | 计费维度表（存储量/读写流量/索引/加工/投递/分区数）；一次性 vs 按量 vs 资源包；**3 个成本优化动作**（关索引、低频存储、生命周期）；不抄价格数字，指向计费页 | 计费概述 `614/45801`（待核） |

### 5.3 `docs/10-ingest/`（本仓库最重的目录）

| 文件 | 回答的问题 | 必须包含 | 官网 |
|---|---|---|---|
| `decision-tree.md` | 我该用哪种方式接 | Mermaid 决策树：环境（主机/容器/Serverless）→ 语言 → 是否有 Agent → 推荐通道；**一张对照表：方式 / 适用场景 / 是否需要装组件 / 延迟 / 上限** | 采集概述 `614/33494` |
| `loglistener.md` | 装了 LogListener 怎么配 | 安装（一键脚本/离线包）；机器组绑定；采集配置 JSON 结构（逐字段）；多行日志（首行正则）；**5 个高频坑**（路径通配、编码、时区、inode 轮转、容器内路径） | LogListener `614/132081`、安装 `614/122939` |
| `kubernetes.md` | 自建 K8s 怎么采 | 两条路对比：控制台配置 vs CRD（推荐 GitOps）；CRD 最小 YAML 全文；DaemonSet 资源占用；容器 stdout / 容器内文件路径 → 宿主机路径映射表 | `614/84184`、`614/61244` |
| `tke.md` | TKE 上怎么一键开 | 开启步骤；与自建 K8s 的差异；日志主题自动创建规则 | `614/101449` |
| `sdk-upload.md` | 我代码里怎么打日志上来 | PutLogs 协议模型（Topic/Partition/LogGroup）；Python 与 Go 各一段最小可跑代码；**批量 vs 单条的性能差**；失败重试策略 | `614/67157` |
| `api-upload.md` | 不用 SDK 直接打 HTTP | 请求签名（TC3-HMAC-SHA256）要点；请求体压缩；错误码表；curl 完整示例 | `614/16873` |
| `appender.md` | Java 项目零改造接入 | Log4j2 / Logback 两种 Appender 完整配置；异步与批量参数；常见报错（鉴权失败/主题不存在） | `614/66244` |
| `fluentbit.md` | 我已有 FluentBit | output 插件配置；与 LogListener 的取舍；缓冲与重试 | `614/95270` |
| `logstash.md` | 我已有 Logstash | output 插件配置；性能参数 | `614/111986` |
| `syslog.md` | 网络设备/系统日志 | Syslog 接入配置；RFC3164/5424 差异；UDP/TCP 选择 | `614/81454` |
| `kafka.md` | 我走 Kafka 协议 | Kafka 协议上传的 topic/分区映射；鉴权方式；吞吐上限；生产端参数建议 | `614/64157` |
| `nginx.md` | 采 Nginx 访问日志 | 日志格式定义 → 索引字段映射；status/upstream_time 的提取；一条完整配置 | `614/37735` |
| `data-import.md` | 我有一堆历史文件 | COS 导入 / 本地文件导入；一次性 vs 周期；格式要求 | `614/66675`（待核） |
| `cloud-products.md` | 云产品日志怎么接 | 支持一键接入的云产品清单（表格）；每类的开关位置 | 采集概述页内 |

### 5.4 `docs/20-search/`

| 文件 | 回答的问题 | 必须包含 | 官网 |
|---|---|---|---|
| `search-basics.md` | 检索为什么查不到 | 索引四类型（全文/键值/分隔符/JSON）对比表；分词与大小写；`*` 与 `""` 语义；**"查不到" 的 7 个原因 → 对应修法** | 索引配置 `614/50922` |
| `cql.md` | 检索语句怎么写 | 语法骨架 `[检索条件] \| [SQL]`；`key:value`、通配、范围 `[1 TO 100]`、正则 `/[0-9]+/`、布尔；**20 条正例 + 10 条反例（错在哪）** | 语法规则 `614/47044` |
| `sql.md` | 统计怎么写 | SELECT/WHERE/GROUP BY/ORDER BY/LIMIT；时间字段 `__TIMESTAMP__`、`__SOURCE__`；`* | SELECT count(*)` 语义；近似聚合取舍 | 统计分析 `614/44062`（待核） |
| `sql-functions.md` | 有哪些函数 | 30 个高频函数速查表（签名 / 作用 / 一个例子）：日期、字符串、JSON、正则、聚合、近似分位 | SQL 函数 `614/44063`（待核） |
| `recipes.md` | 直接给我能用的句子 | **50 条配方**，分 8 组：错误率、P99 延迟、Top N 来源 IP、Nginx 状态码分布、JSON 字段展开、慢 SQL、异常关键词聚类、同比环比。每条：问题 / 语句 / 输出长什么样 | SQL 案例 `614/103751` |
| `index-tuning.md` | 查询慢 / 太贵 | 索引裁剪决策表（哪些字段必须建、哪些只建全文）；字段类型选错的代价；分区与查询范围 | 索引配置 `614/50922` |

### 5.5 `docs/30-process/`

| 文件 | 回答的问题 | 必须包含 | 官网 |
|---|---|---|---|
| `data-process.md` | 入库前想改数据 | 加工任务模型（源主题 → SQL → 目标主题）；**5 个实用加工模板**（脱敏、字段提取、丢弃调试日志、补字段、拆分多主题）；加工失败的调试方法 | 数据加工 `614/63923`（待核） |
| `scheduled-sql.md` | 想定时跑统计 | 定时 SQL 的调度表达式、结果落地方式（写回主题 / 投递 / 通知）；与仪表盘的取舍 | 定时 SQL `614/102533`（待核） |

### 5.6 `docs/40-deliver/`

| 文件 | 回答的问题 | 必须包含 | 官网 |
|---|---|---|---|
| `delivery-matrix.md` | 数据要送出去，送哪 | 一张矩阵：COS / Ckafka / SCF / DLC / Splunk / 自建 ES，列 = 适用场景 / 延迟 / 是否压缩 / 成本 / 坑 | 投递与消费 `614/14034`（待核） |
| `cos.md` | 归档到对象存储 | 投递任务配置字段；文件命名与分区规则；Parquet/CSV 选择 | 同上 |
| `ckafka.md` | 送到消息队列做二次消费 | Topic 映射；消费组；积压排查 | 同上 |
| `scf.md` | 触发函数做实时处理 | 触发器配置；事件结构 JSON 样例；幂等设计 | 同上 |
| `consumption.md` | 我程序里直接消费 | 消费组 / 游标 / 并发；与投递的取舍；断点续传 | 同上 |

### 5.7 `docs/50-observe/`

| 文件 | 回答的问题 | 必须包含 | 官网 |
|---|---|---|---|
| `dashboard.md` | 怎么做一块看板 | 图表类型选择表；变量与联动；**3 个可直接抄的看板**（Nginx 可用性、应用错误率、成本趋势）的图表配置 | 仪表盘 `614/74519`（待核） |
| `alarm.md` | 出事怎么通知我 | 告警策略结构（监控对象/条件/周期/通知）；**5 个模板**（错误数突增、无数据、P99 超阈、关键词命中、投递失败）；抑制与静默 | 监控告警 `614/44223`（待核） |
| `metrics.md` | 指标能不能一起看 | 指标主题能力边界；Prometheus 兼容接入方式；与日志主题的联合查询 | 产品概述页内 |
| `resource-graph.md` | 出问题怎么定位关联资源 | 资源图谱的节点/边模型；典型排障路径（告警 → 主题 → 采集配置 → 机器组） | 资源图谱 `614/138312`（待核） |

### 5.8 `docs/60-ai/`（差异化重点）

| 文件 | 回答的问题 | 必须包含 | 官网 |
|---|---|---|---|
| `mcp-server.md` | 怎么让 Claude/Cursor 直接查我的日志 | 安装命令；config JSON 全文；**工具清单（工具名 / 入参 / 返回）**；3 段真实对话示例；权限最小化建议 | MCP Server `614/118699` |
| `skill.md` | 有没有更省事的 | CLS Skill 的安装与触发词；能做什么 / 不能做什么；与 MCP 的取舍 | Skill `614/134711` |
| `nl2query.md` | 自然语言 → 查询语句 | **意图映射表 40 条**：用户怎么说 → 生成哪条 CQL/SQL → 需要哪些字段存在；这是全仓库对 AI 价值最高的一页 | 自研 |
| `agent-integration.md` | 我要把 CLS 接进我自己的 Agent | `llms.txt` 的消费方式；`AGENTS.md` 片段可直接复制；检索结果的裁剪策略（避免撑爆上下文） | 自研 |

### 5.9 `docs/90-ops/`

| 文件 | 回答的问题 | 必须包含 | 官网 |
|---|---|---|---|
| `quotas.md` | 有什么上限 | 规格表：主题数/分区数/单条大小/写入 QPS/检索并发/保留天数；超限报错码 | 规格与限制 `614/70341`（待核） |
| `billing.md` | 钱花在哪 | 计费项拆解 + **成本归因方法**（按主题打 tag）；3 个省钱动作的前后对比 | 计费 `614/45801`（待核） |
| `iam.md` | 权限怎么给 | CAM 策略模板（只读 / 只写 / 管理员）JSON；子账号 + API 密钥最佳实践；临时密钥 | 权限管理 `614/35564`（待核） |
| `troubleshooting.md` | 出错了怎么办 | **40 条现象 → 原因 → 处置** 三列表；按"采集不到 / 查不到 / 投递失败 / 告警不响"分组；每条给一条可执行命令或检查项 | FAQ `614/39707`（待核） |
| `release-notes.md` | 最近有什么变化 | 从官网「动态与公告」提炼的**能力级**变更（不抄公告原文），带日期 | 动态与公告 `614/140981` |

### 5.10 `docs/api-cheatsheet.md`

不搬 286 篇 API 文档，只做一页：

- 高频接口 12 个（PutLogs / SearchLog / CreateTopic / ModifyIndex / CreateAlarm ...）：`Action` / 用途 / 关键入参 / 返回关键字段 / 常见错误码。
- 统一签名说明 + 一个 `curl` 完整示例。
- 末尾："完整 API 见 API 中心"（链到官网 API 文档首页）。

---

## 6. examples 规格

**统一四件套**（缺一不算完成）：

```
<name>/
├── README.md        # 三条命令跑通 + 预期输出 + 失败排查
├── .env.example     # 全部占位符
├── Makefile         # make run / make dry-run / make clean
└── <源码>
```

| 目录 | 示例 | 做什么 | 验证方式 |
|---|---|---|---|
| `python/put_logs` | 写日志 | 构造 LogGroup，批量写 100 条 | `make dry-run` 打印请求体；有凭证时校验返回 200 |
| `python/search_log` | 检索 | 按时间 + CQL 检索，分页取全量 | 同上，输出命中条数 |
| `python/sql_query` | 统计 | 跑一条 P99 延迟 SQL | 打印结果表 |
| `python/topic_crud` | 资源管理 | 建/查/改/删日志主题 | dry-run 打印请求 |
| `python/alarm_crud` | 告警 | 建一条错误数告警 | dry-run |
| `python/mcp_client` | MCP | 以 MCP 客户端身份调 CLS MCP Server | 本地起 server，跑一次 `list_topics` |
| `go/kafka_producer` | Kafka 写入 | 用 Kafka 协议打日志 | 本地 kafka 或 dry-run |
| `go/sdk_put_logs` | SDK 写入 | 与上面对比吞吐 | benchmark 输出 |
| `go/search` | 检索 | 官方 SDK 检索 | dry-run |
| `node/kafka_producer` | Kafka | Node 生产端 | dry-run |
| `node/fluentbit_alternative` | 替代方案 | 轻量采集器最小实现 | 打印发送的 payload |
| `java/logback_appender` | 零改造 | logback.xml 全文 + 一个 Spring Boot demo | `mvn test` 断言 appender 初始化成功 |
| `java/log4j2_appender` | 零改造 | log4j2.xml 全文 | 同上 |
| `k8s/crd` | GitOps | CRD 全套 YAML（LogConfig / MachineGroup） | `kubectl apply --dry-run=client` |
| `k8s/daemonset` | 自建 | DaemonSet + ConfigMap 全量 | 同上 |
| `docker/compose-nginx-fluentbit` | 全链路 | compose 起 nginx + fluentbit，日志进 CLS | `docker compose up` 后本地先写文件，凭证可选 |
| `docker/compose-loglistener` | 全链路 | LogListener 容器化采集 | 同上 |

> 所有示例遵守：**默认 dry-run 不碰真实资源**，必须 `--apply` 或 `APPLY=1` 才真打。

---

## 7. schemas 规格

| 文件 | 描述对象 | 用途 |
|---|---|---|
| `topic.json` | 日志主题创建参数 | 让 AI 生成合法 CreateTopic 请求 |
| `index.json` | 索引配置 | 校验字段类型拼写 |
| `alarm-policy.json` | 告警策略 | 校验条件表达式 |
| `crd-cls.yaml` | K8s CRD（OpenAPI v3 schema） | `kubectl` 校验 |
| `loglistener-config.json` | 采集配置 | 校验路径/编码/多行规则 |

每个 schema 配 `samples/*.json` 一份通过校验的样例，`scripts/validate_frontmatter.py` 顺带校验 schema 自身合法性。

---

## 8. scripts 规格

| 脚本 | 作用 | 何时跑 |
|---|---|---|
| `check_links.py` | 扫描全部 md 的外链，HEAD 请求，报 4xx/5xx | 每次 PR |
| `validate_frontmatter.py` | 六字段齐全、`official` 是 `cloud.tencent.com` 域、`verified` 是合法日期 | 每次 PR |
| `build_llms.py` | 由 front-matter 生成 `llms.txt` / `llms-full.txt` | 每次 PR（产物入库） |
| `verify_official.py` | 拉官网页面标题，与仓库记录的标题比对，不一致标记"官网已漂移" | 每周定时 |
| `run_examples.py` | 遍历 examples 跑 `make dry-run` | 每次 PR |

CI：`.gongfeng-ci.yml`（工蜂）+ `.github/workflows/docs.yml`（对外镜像），步骤一致。

---

## 9. front-matter 规范

每篇 `docs/**/*.md` 必须有：

```yaml
---
title: 检索语句怎么写          # 中文短标题
question: 怎么用 CQL 检索日志   # 用户原话式提问，用于 AI 匹配
outputs: ["可执行的检索语句"]    # 读完能产出什么
official: https://cloud.tencent.com/document/product/614/47044
verified: 2026-12-07
tags: [search, cql]
status: ga                      # ga | beta | unsupported
---
```

- `question` 决定这篇会不会被 AI 命中，必须写成**用户会说的话**，不是文档标题。
- `status: unsupported` 用于写"这个我们不支持"，避免 AI 幻觉出能力。

---

## 10. llms.txt 规范

```
# 腾讯云 CLS
> 一体化日志服务：采集、存储、检索分析、加工、投递、告警。

## 开始
- docs/00-start/what-is-cls.md — 这是什么
- docs/00-start/quickstart-5min.md — 5 分钟跑通

## 采集
- docs/10-ingest/decision-tree.md — 我该用哪种接入方式
...
```

规则：每条一行，`路径 — 它回答的问题`；按目录分组；总长 ≤ 100 行；`llms-full.txt` 是全量拼接，供长上下文模型。

---

## 11. 官网覆盖矩阵（700+ → 46）

| 官网文档板块 | 篇数（约） | 仓库处理 |
|---|---|---|
| 产品简介 / 购买指南 | 20 | 压缩为 `00-start` 5 篇，购买指南不入库 |
| 采集接入 | 60 | 全量覆盖核心 14 篇（云产品接入压成 1 张表） |
| 检索分析 | 40 | 6 篇 + 50 条配方 |
| 数据处理 / 定时 SQL | 15 | 2 篇 |
| 投递与消费 | 20 | 5 篇 |
| 仪表盘 / 告警 / 图谱 | 25 | 4 篇 |
| AI 能力（MCP / Skill） | 10 | 4 篇（并新增 `nl2query.md`） |
| 运维（配额/计费/权限/FAQ） | 30 | 5 篇 |
| 动态与公告 | 滚动 | 1 篇（能力级摘要） |
| **API 文档** | 286 | **不搬**，只做 1 页速查 |
| 视频专区 / 历史版本 | — | **不搬** |

**明确不做**：截图搬家、逐篇镜像、价格数字固化、控制台全量菜单说明。

---

## 12. 分期计划

| 期 | 内容 | 交付物 | 预估 |
|---|---|---|---|
| **P0** | 骨架 + 根文件 + `00-start` 5 篇 + `20-search/cql.md` + `60-ai/mcp-server.md` + `llms.txt` + 3 个 Python 示例 + 5 个脚本 | 能让 AI 读、能跑通写日志与检索 | 2 天 |
| **P1** | `10-ingest` 全 14 篇 + `k8s/` `java/` `docker/` 示例 | 覆盖 90% 接入咨询 | 3 天 |
| **P2** | `20-search` 剩余 5 篇（含 50 条配方）+ `30-process` + `40-deliver` + `schemas/` | 查询与投递可自助 | 3 天 |
| **P3** | `50-observe` + `90-ops` + `60-ai` 剩余 3 篇 + 英文版 + CI + 漂移检测 | 可对外发布 | 2 天 |

**P0 第一件事**：跑 `verify_official.py` 把 §5 里所有"待核"的 ID 校验一遍，错的直接改，不许带着错链接往下写。

---

## 13. 对外发布前置检查（DoD）

- [ ] 46 篇全部有合法 front-matter，`official` 全部可达
- [ ] `llms.txt` 覆盖 100%，`llms-full.txt` 可被 200k 上下文一次读完
- [ ] 17 个示例 `make dry-run` 全绿
- [ ] `check_links.py` 0 死链
- [ ] 全仓库 grep 无真实 `<SecretId>` 值、无内网域名、无工蜂内部链接
- [ ] LICENSE / NOTICE / SECURITY / CONTRIBUTING 齐备
- [ ] OSS 开源审批通过
- [ ] README 首屏能在 10 秒内回答"这是什么 / 能干什么 / 怎么开始"

---

## 14. 风险与待定

| 风险 | 影响 | 应对 |
|---|---|---|
| 官网文档改版导致 ID 失效 | 链接 404 | `verify_official.py` 每周跑，失败即开 issue |
| 示例依赖真实账号才能跑 | CI 无法全覆盖 | dry-run 兜底 + 每周一次带凭证的真实回归 |
| 与官网措辞不一致被质疑 | 合规风险 | NOTICE 声明"改写，非官方文档镜像" |
| 能力快速迭代 | 文档过期 | `verified` 字段 + `CHANGELOG.md` 能力级记录 |
| 46 篇仍不够覆盖长尾 | 用户找不到 | 每篇末尾"官网完整文档"入口，明确边界 |

**待用户拍板**：
1. 对外镜像放 GitHub 还是只留工蜂？（影响 CI 写法）
2. 示例是否要带真实跑通的截图/GIF？（增加体积，但对转化有帮助）
3. 英文版是 P3 一把做完，还是先做 README + `00-start`？
