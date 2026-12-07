---
title: API 参考
question: CLS 有哪些 API？完整接口清单在哪？
outputs: ["按分类的 API 索引与用途"]
official: https://cloud.tencent.com/document/api/614/56480
verified: 2026-12-07
tags: [api]
status: ga
---

# API 参考

CLS 开放 API 全量索引，共 40 个分类、231 个接口。本页由
`scripts/sync_api.py` 从官方 API 中心自动生成，`schemas/api-index.json` 是
机器可读版本。

> 签名与调用方式见 `docs/api-cheatsheet.md`。

## 主题管理相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateTopic | 创建主题 | 创建日志或指标主题 | [查看](https://cloud.tencent.com/document/api/614/56456) |
| ModifyTopic | 修改主题 | 修改日志或指标主题 | [查看](https://cloud.tencent.com/document/api/614/56453) |
| DeleteTopic | 删除主题 | 删除日志或指标主题 | [查看](https://cloud.tencent.com/document/api/614/56455) |
| DescribeTopics | 获取主题列表 | 获取日志或指标主题列表 | [查看](https://cloud.tencent.com/document/api/614/56454) |

## 日志集管理相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateLogset | 创建日志集 | 创建日志集 | [查看](https://cloud.tencent.com/document/api/614/58626) |
| DeleteLogset | 删除日志集 | 删除日志集 | [查看](https://cloud.tencent.com/document/api/614/58625) |
| ModifyLogset | 修改日志集 | 修改日志集信息默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/58623) |
| DescribeLogsets | 获取日志集列表 | 获取日志集信息列表 | [查看](https://cloud.tencent.com/document/api/614/58624) |

## 索引相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateIndex | 创建索引 | 创建索引默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/56445) |
| DeleteIndex | 删除索引配置 | 删除日志主题的索引配置 | [查看](https://cloud.tencent.com/document/api/614/56444) |
| ModifyIndex | 修改索引 | 修改腾讯云CLS日志主题的索引配置 | [查看](https://cloud.tencent.com/document/api/614/56442) |
| DescribeIndex | 获取索引配置信息 | 获取索引配置信息默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/56443) |
| CreateRebuildIndexTask | 创建重建索引任务 |  | [查看](https://cloud.tencent.com/document/api/614/127536) |
| CancelRebuildIndexTask | 取消重建索引任务 |  | [查看](https://cloud.tencent.com/document/api/614/127537) |
| EstimateRebuildIndexTask | 预估重建索引任务 |  | [查看](https://cloud.tencent.com/document/api/614/127534) |
| DescribeRebuildIndexTasks | 获取重建索引任务列表 | 获取索引重建任务列表 | [查看](https://cloud.tencent.com/document/api/614/127535) |

## 仪表盘订阅相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateDashboardSubscribe | 创建仪表盘订阅 | 创建仪表盘订阅默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/105781) |
| DeleteDashboardSubscribe | 删除仪表盘订阅 | 删除仪表盘订阅默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/105780) |
| ModifyDashboardSubscribe | 修改仪表盘订阅 | 修改仪表盘订阅默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/105778) |
| DescribeDashboardSubscribes | 获取仪表盘订阅列表 | 获取仪表盘订阅列表 | [查看](https://cloud.tencent.com/document/api/614/105779) |
| SearchDashboardSubscribe | 预览仪表盘订阅 | 预览仪表盘订阅默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/105777) |

## 主题分区(已废弃)相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| DescribePartitions | 获取分区列表 | 获取日志主题分区列表 | [查看](https://cloud.tencent.com/document/api/614/56470) |
| SplitPartition | 分裂主题分区 |  | [查看](https://cloud.tencent.com/document/api/614/56468) |
| MergePartition | 合并分区 |  | [查看](https://cloud.tencent.com/document/api/614/56469) |

## 机器组相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateMachineGroup | 创建机器组 |  | [查看](https://cloud.tencent.com/document/api/614/56440) |
| DeleteMachineGroup | 删除机器组 |  | [查看](https://cloud.tencent.com/document/api/614/56439) |
| ModifyMachineGroup | 修改机器组 |  | [查看](https://cloud.tencent.com/document/api/614/56436) |
| DescribeMachineGroups | 获取机器组列表 |  | [查看](https://cloud.tencent.com/document/api/614/56438) |
| DescribeMachines | 获取机器状态 |  | [查看](https://cloud.tencent.com/document/api/614/56437) |
| AddMachineGroupInfo | 添加机器组信息 | 增量添加机器组IP或标签信息 | [查看](https://cloud.tencent.com/document/api/614/82425) |
| DeleteMachineGroupInfo | 删除机器组信息 | 删除机器组中的IP或标签信息 | [查看](https://cloud.tencent.com/document/api/614/82424) |

## Agent采集相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| DescribeAgentConfigs | 获取采集配置 |  | [查看](https://cloud.tencent.com/document/api/614/134205) |

## 日志采集配置相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateConfig | 创建采集规则配置 |  | [查看](https://cloud.tencent.com/document/api/614/58620) |
| DeleteConfig | 删除采集规则配置 |  | [查看](https://cloud.tencent.com/document/api/614/58619) |
| ModifyConfig | 修改采集规则配置 | 修改采集规则配置 | [查看](https://cloud.tencent.com/document/api/614/58614) |
| DescribeConfigs | 获取采集规则配置 |  | [查看](https://cloud.tencent.com/document/api/614/58616) |
| ApplyConfigToMachineGroup | 应用采集配置到指定机器组 |  | [查看](https://cloud.tencent.com/document/api/614/58621) |
| DeleteConfigFromMachineGroup | 删除应用到机器组的采集配置 |  | [查看](https://cloud.tencent.com/document/api/614/58618) |
| DescribeConfigMachineGroups | 获取采集规则配置所绑定的机器组 |  | [查看](https://cloud.tencent.com/document/api/614/58617) |
| DescribeMachineGroupConfigs | 获取机器组绑定的采集规则配置 |  | [查看](https://cloud.tencent.com/document/api/614/58615) |
| DeleteConfigExtra | 删除特殊采集规则配置 | 删除自建K8S环境中的特殊采集规则配置 | [查看](https://cloud.tencent.com/document/api/614/71165) |
| DescribeConfigExtras | 获取特殊采集配置 | 获取特殊采集配置 | [查看](https://cloud.tencent.com/document/api/614/71164) |
| CreateConfigExtra | 创建特殊采集配置任务 | 创建特殊采集配置任务 | [查看](https://cloud.tencent.com/document/api/614/71166) |
| ModifyConfigExtra | 修改特殊采集配置任务 | 修改特殊采集配置任务 | [查看](https://cloud.tencent.com/document/api/614/71163) |

## 日志相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| SearchLog | 检索分析日志 | 检索分析日志 | [查看](https://cloud.tencent.com/document/api/614/56447) |
| DescribeLogHistogram | 获取日志数量直方图 | 构建日志数量直方图默认接口请求频率限制：10000次/秒 | [查看](https://cloud.tencent.com/document/api/614/71726) |
| DescribeLogContext | 上下文检索 | 搜索日志上下文附近的内容 | [查看](https://cloud.tencent.com/document/api/614/56448) |
| UploadLog | 上传日志 | 将日志数据写入指定日志主题 | [查看](https://cloud.tencent.com/document/api/614/59470) |
| CreateExport | 创建日志下载任务 | 创建日志下载任务 | [查看](https://cloud.tencent.com/document/api/614/56451) |
| DeleteExport | 删除日志下载任务 | 删除日志下载任务 | [查看](https://cloud.tencent.com/document/api/614/56450) |
| DescribeExports | 获取日志下载任务列表 | 获取日志下载任务列表 | [查看](https://cloud.tencent.com/document/api/614/56449) |
| GetMetricLabelValues | 获取指标标签列表 |  | [查看](https://cloud.tencent.com/document/api/614/126717) |

## 指标采集配置相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateHostMetricConfig | 创建主机指标采集配置 |  | [查看](https://cloud.tencent.com/document/api/614/126735) |
| CreateMetricConfig | 创建指标采集配置 |  | [查看](https://cloud.tencent.com/document/api/614/126734) |
| DeleteHostMetricConfig | 删除主机指标采集配置 |  | [查看](https://cloud.tencent.com/document/api/614/126733) |
| ModifyHostMetricConfig | 修改主机指标采集配置 |  | [查看](https://cloud.tencent.com/document/api/614/126726) |
| DeleteMetricConfig | 删除指标采集配置 |  | [查看](https://cloud.tencent.com/document/api/614/126732) |
| ModifyMetricConfig | 修改指标采集配置 | 修改指标采集配置 | [查看](https://cloud.tencent.com/document/api/614/126725) |
| DescribeClusterBaseMetricConfigs | 获取集群指标基础监控采集配置 | 获取指标订阅配置 | [查看](https://cloud.tencent.com/document/api/614/126731) |
| DescribeClusterMetricConfigs | 获取集群指标采集配置 | 获取指标订阅配置 | [查看](https://cloud.tencent.com/document/api/614/126730) |
| DescribeHostMetricConfigs | 获取主机指标采集配置列表 |  | [查看](https://cloud.tencent.com/document/api/614/126729) |
| DescribeTopicBaseMetricConfigs | 获取指标基础监控采集配置 | 获取指标订阅配置 | [查看](https://cloud.tencent.com/document/api/614/126728) |
| DescribeTopicMetricConfigs | 获取指标采集配置 | 获取指标订阅配置 | [查看](https://cloud.tencent.com/document/api/614/126727) |

## 指标相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| QueryMetric | 指标查询（最新值查询） | 查询指定时刻指标的最新值 | [查看](https://cloud.tencent.com/document/api/614/98729) |
| QueryRangeMetric | 指标查询（范围查询） |  | [查看](https://cloud.tencent.com/document/api/614/98728) |
| DeleteRecordingRuleTask | 删除预聚合任务 |  | [查看](https://cloud.tencent.com/document/api/614/131369) |
| DeleteRecordingRuleYamlTask | 删除YAML预聚合任务 | 删除YAML预聚合任务 | [查看](https://cloud.tencent.com/document/api/614/131368) |
| DescribeRecordingRuleTask | 获取预聚合任务列表 | 获取预聚合任务列表默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/131367) |
| DescribeRecordingRuleYamlTask | 获取YAML预聚合任务列表 | 获取yaml预聚合任务列表默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/131366) |
| ModifyRecordingRuleTask | 修改预聚合任务 | 修改定时预聚合任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/131365) |
| CreateRecordingRuleTask | 创建预聚合任务 |  | [查看](https://cloud.tencent.com/document/api/614/131371) |
| CreateRecordingRuleYamlTask | 通过YAML批量创建预聚合任务 |  | [查看](https://cloud.tencent.com/document/api/614/131370) |
| ModifyRecordingRuleYamlTask | 修改YAML创建预聚合任务 | 通过YAML文件修改指标预聚合任务 | [查看](https://cloud.tencent.com/document/api/614/131364) |

## 服务相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| OpenClsService | 开通日志服务 |  | [查看](https://cloud.tencent.com/document/api/614/132611) |
| GetClsService | 查询日志服务是否开通 |  | [查看](https://cloud.tencent.com/document/api/614/132612) |

## 告警策略相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateAlarm | 创建告警策略 | 配置监控对象、触发条件、告警级别及通知渠道 | [查看](https://cloud.tencent.com/document/api/614/56466) |
| ModifyAlarm | 修改告警策略 | 修改告警策略 | [查看](https://cloud.tencent.com/document/api/614/56459) |
| DeleteAlarm | 删除告警策略 | 删除告警策略 | [查看](https://cloud.tencent.com/document/api/614/56464) |
| DescribeAlarms | 获取告警策略列表 | 获取告警策略列表 | [查看](https://cloud.tencent.com/document/api/614/56461) |
| CreateAlarmNotice | 创建通知渠道组 | 创建腾讯云日志服务（CLS）的通知渠道组 | [查看](https://cloud.tencent.com/document/api/614/56465) |
| CreateAlarmShield | 创建告警屏蔽规则 | 创建告警屏蔽规则 | [查看](https://cloud.tencent.com/document/api/614/103652) |
| DeleteAlarmShield | 删除告警屏蔽规则 | 删除告警屏蔽规则 | [查看](https://cloud.tencent.com/document/api/614/103651) |
| ModifyAlarmShield | 修改告警屏蔽规则 | 修改告警屏蔽规则 | [查看](https://cloud.tencent.com/document/api/614/103649) |
| CreateNoticeContent | 创建通知内容模板 | 创建通知内容 | [查看](https://cloud.tencent.com/document/api/614/111716) |
| CreateWebCallback | 创建告警渠道回调配置 | 创建告警渠道回调配置 | [查看](https://cloud.tencent.com/document/api/614/115231) |
| DeleteAlarmNotice | 删除通知渠道组 | 删除腾讯云CLS（日志服务）中的通知渠道组 | [查看](https://cloud.tencent.com/document/api/614/56463) |
| DeleteNoticeContent | 删除通知内容模板 | 删除通知内容配置默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/111715) |
| DeleteWebCallback | 删除告警渠道回调配置 | 删除告警渠道回调配置 | [查看](https://cloud.tencent.com/document/api/614/115230) |
| ModifyAlarmNotice | 修改通知渠道组 | 修改通知渠道组 | [查看](https://cloud.tencent.com/document/api/614/56458) |
| ModifyNoticeContent | 修改通知内容模板 | 修改通知内容模板配置 | [查看](https://cloud.tencent.com/document/api/614/111713) |
| ModifyWebCallback | 修改告警渠道回调配置 | 修改告警渠道回调配置 | [查看](https://cloud.tencent.com/document/api/614/115228) |
| DescribeAlarmNotices | 获取通知渠道组列表 | 获取腾讯云日志服务（CLS）的通知渠道组列表 | [查看](https://cloud.tencent.com/document/api/614/56462) |
| DescribeNoticeContents | 获取通知内容模板 |  | [查看](https://cloud.tencent.com/document/api/614/111714) |
| DescribeWebCallbacks | 获取告警渠道回调配置列表 |  | [查看](https://cloud.tencent.com/document/api/614/115229) |
| DescribeAlertRecordHistory | 获取告警历史 |  | [查看](https://cloud.tencent.com/document/api/614/90291) |
| GetAlarmLog | 获取告警策略执行详情 | 获取告警策略执行详情默认接口请求频率限制：30次/秒 | [查看](https://cloud.tencent.com/document/api/614/56460) |
| DescribeAlarmShields | 获取告警屏蔽配置规则 |  | [查看](https://cloud.tencent.com/document/api/614/103650) |

## 数据加工相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| DeleteDataTransform | 删除数据加工任务 | 删除数据加工任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/72183) |
| CheckFunction | 语法校验接口 | 验证加工语句合法性 | [查看](https://cloud.tencent.com/document/api/614/101381) |
| CreateDataTransform | 创建数据加工任务 | 创建数据加工任务 | [查看](https://cloud.tencent.com/document/api/614/72184) |
| DescribeDataTransformInfo | 获取数据加工任务列表基本信息 | 获取数据加工任务列表基本信息默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/72182) |
| ModifyDataTransform | 修改数据加工任务 | 修改数据加工任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/72181) |

## 控制台定制相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateConsole | 创建DataSight控制台 | 创建DataSight控制台默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/129856) |
| DeleteConsole | 删除DataSight控制台 | 删除DataSight控制台默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/129855) |
| ModifyConsole | 编辑DataSight控制台 | 编辑DataSight控制台默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/129853) |
| CreateMetricSubscribe | 创建指标订阅配置 |  | [查看](https://cloud.tencent.com/document/api/614/126723) |
| DeleteMetricSubscribe | 删除指标订阅配置 |  | [查看](https://cloud.tencent.com/document/api/614/126722) |
| DescribeMetricSubscribePreview | 指标订阅数据预览 | 创建指标订阅配置预览 | [查看](https://cloud.tencent.com/document/api/614/126720) |
| ModifyMetricSubscribe | 修改指标订阅配置 | 更新指标采集任务 | [查看](https://cloud.tencent.com/document/api/614/126718) |
| DescribeMetricCorrectDimension | 获取指标校准维度信息 |  | [查看](https://cloud.tencent.com/document/api/614/126721) |
| DescribeMetricSubscribes | 获取指标订阅配置 |  | [查看](https://cloud.tencent.com/document/api/614/126719) |
| DescribeConsoles | 查询DataSight控制台实例列表 | 查询DataSight控制台实例列表 | [查看](https://cloud.tencent.com/document/api/614/129854) |
| CreateConsoleSharing | 创建免密分享 |  | [查看](https://cloud.tencent.com/document/api/614/109800) |
| DeleteConsoleSharing | 删除免密分享 |  | [查看](https://cloud.tencent.com/document/api/614/109799) |
| DescribeConsoleSharingList | 获取免密分享列表 |  | [查看](https://cloud.tencent.com/document/api/614/109798) |
| ModifyConsoleSharing | 修改免密分享 |  | [查看](https://cloud.tencent.com/document/api/614/109797) |

## Kafka协议消费相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CloseKafkaConsumer | 关闭Kafka协议消费 |  | [查看](https://cloud.tencent.com/document/api/614/72340) |
| DescribeKafkaConsumerGroupDetail | 获取Kafka协议消费组详情 |  | [查看](https://cloud.tencent.com/document/api/614/123312) |
| DescribeKafkaConsumerGroupList | 获取Kafka协议消费组列表 |  | [查看](https://cloud.tencent.com/document/api/614/123311) |
| ModifyKafkaConsumer | 修改Kafka协议消费信息 |  | [查看](https://cloud.tencent.com/document/api/614/95720) |
| ModifyKafkaConsumerGroupOffset | 修改Kafka协议消费组点位 |  | [查看](https://cloud.tencent.com/document/api/614/123310) |
| OpenKafkaConsumer | 打开Kafka协议消费 |  | [查看](https://cloud.tencent.com/document/api/614/72339) |
| DescribeKafkaConsumerPreview | kafka协议消费预览接口 | 预览日 | [查看](https://cloud.tencent.com/document/api/614/126751) |
| DescribeKafkaConsumerTopics | 获取kafka协议消费主题信息列表 | 获取kafka协议消费主题信息列表默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/126750) |
| DescribeKafkaConsumer | 获取Kafka协议消费信息 |  | [查看](https://cloud.tencent.com/document/api/614/95719) |

## 投递CKafka任务相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateConsumer | 创建投递Ckafka任务 | 创建投递CKafka任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/66228) |
| DeleteConsumer | 删除投递Ckafka任务 |  | [查看](https://cloud.tencent.com/document/api/614/66227) |
| DescribeConsumerPreview | 投递kafka数据预览 | kafka投递数据预览默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/126737) |
| DescribeConsumers | 获取投递到Ckafka的任务配置列表 |  | [查看](https://cloud.tencent.com/document/api/614/126736) |
| ModifyConsumer | 修改投递Ckafka任务 | 修改投递Ckafka任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/66225) |
| DescribeConsumer | 获取投递配置 | 获取投递配置 | [查看](https://cloud.tencent.com/document/api/614/66226) |

## Kafka数据订阅相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| DescribeKafkaRecharges | 获取Kafka数据订阅任务列表 | 获取Kafka数据订阅任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/94446) |
| CreateKafkaRecharge | 创建Kafka数据订阅任务 | 创建Kafka数据订阅任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/94448) |
| ModifyKafkaRecharge | 修改Kafka数据订阅任务 | 修改Kafka数据订阅任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/94445) |
| DeleteKafkaRecharge | 删除Kafka数据订阅任务 | 删除Kafka数据订阅任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/94447) |
| PreviewKafkaRecharge | Kafka数据订阅日志预览 | 预览Kafka数据订阅任务客户日志信息默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/94444) |
| CheckRechargeKafkaServer | Kafka服务集群连通性校验 | 校验Kafka服务集群是否可以正常访问默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/94449) |

## 投递COS任务相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateShipper | 新建投递到COS的任务 |  | [查看](https://cloud.tencent.com/document/api/614/58747) |
| DeleteShipper | 删除投递COS任务 |  | [查看](https://cloud.tencent.com/document/api/614/58746) |
| DescribeShipperTasks | 获取投递任务列表 | 获取投递任务列表 | [查看](https://cloud.tencent.com/document/api/614/58745) |
| DescribeShippers | 获取投递到COS的任务配置信息 |  | [查看](https://cloud.tencent.com/document/api/614/58744) |
| ModifyShipper | 修改投递COS任务 | 修改现有投递规则 | [查看](https://cloud.tencent.com/document/api/614/58743) |
| RetryShipperTask | 重试失败的投递任务 |  | [查看](https://cloud.tencent.com/document/api/614/58742) |

## 仪表盘相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| DeleteDashboard | 删除仪表盘 | 删除仪表盘默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/127510) |
| DescribeDashboards | 获取仪表盘 | 获取仪表盘默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/95636) |
| CreateDashboard | 创建仪表盘 | 创建仪表盘默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/127511) |
| ModifyDashboard | 修改仪表盘 | 修改仪表盘默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/127509) |

## 投递SCF任务相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateDeliverCloudFunction | 创建投递SCF任务 | 创建投递SCF任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/101967) |

## 定时SQL分析相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| DeleteScheduledSql | 删除定时SQL分析任务 | 删除定时SQL分析任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/95520) |
| DescribeScheduledSqlInfo | 获取定时SQL分析任务列表 | 获取腾讯云日志服务（CLS）的定时SQL分析任务列表 | [查看](https://cloud.tencent.com/document/api/614/95519) |
| CreateScheduledSql | 创建定时SQL分析任务 | 创建定时SQL分析任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/95138) |
| ModifyScheduledSql | 修改定时SQL分析任务 | 修改定时SQL分析任务 | [查看](https://cloud.tencent.com/document/api/614/95518) |

## COS数据导入任务相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| SearchCosRechargeInfo | 预览cos导入信息 | 预览cos导入信息默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/97126) |
| CreateCosRecharge | 创建cos导入任务 | 创建cos导入任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/88100) |
| DeleteCosRecharge | 删除cos导入任务 | 删除cos导入任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/117835) |
| ModifyCosRecharge | 修改cos导入任务 | 修改cos导入任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/88098) |
| DescribeCosRecharges | 获取cos导入配置 | 获取cos导入配置默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/88099) |

## RemoteWrite相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| DescribeRemoteWriteTasks | 获取RemoteWrite投递任务列表页 |  | [查看](https://cloud.tencent.com/document/api/614/134201) |
| DeleteRemoteWriteTask | 删除RemoteWrite任务 |  | [查看](https://cloud.tencent.com/document/api/614/134202) |
| CreateRemoteWriteTask | 创建RemoteWrite任务 |  | [查看](https://cloud.tencent.com/document/api/614/134203) |
| ModifyRemoteWriteTask | 修改RemoteWrite任务 |  | [查看](https://cloud.tencent.com/document/api/614/134200) |

## 云产品接入相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| DescribeCloudProductLogTasks | 查看云产品日志投递任务列表 |  | [查看](https://cloud.tencent.com/document/api/614/117419) |
| CreateCloudProductLogCollection | 创建云产品日志投递 |  | [查看](https://cloud.tencent.com/document/api/614/117421) |
| DeleteCloudProductLogCollection | 删除云产品日志投递 | 删除云产品日志投递任务 | [查看](https://cloud.tencent.com/document/api/614/117420) |
| ModifyCloudProductLogCollection | 修改云产品日志投递 |  | [查看](https://cloud.tencent.com/document/api/614/117418) |

## 统一消费相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CommitConsumerOffsets | 提交消费点位 |  | [查看](https://cloud.tencent.com/document/api/614/126716) |
| CreateConsumerGroup | 创建消费组 |  | [查看](https://cloud.tencent.com/document/api/614/126715) |
| DeleteConsumerGroup | 删除消费组 |  | [查看](https://cloud.tencent.com/document/api/614/126714) |
| DescribeConsumerGroups | 获取消费组列表 |  | [查看](https://cloud.tencent.com/document/api/614/126713) |
| DescribeConsumerOffsets | 获取消费组点位信息 | 获取消费组点位信息 | [查看](https://cloud.tencent.com/document/api/614/126712) |
| ModifyConsumerGroup | 更新消费组信息 |  | [查看](https://cloud.tencent.com/document/api/614/126711) |
| SendConsumerHeartbeat | 消费组心跳 |  | [查看](https://cloud.tencent.com/document/api/614/126710) |

## AI相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| ChatCompletions | 对话 |  | [查看](https://cloud.tencent.com/document/api/614/130043) |

## 投递DLC任务相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| DescribeDlcDelivers | 获取DLC投递任务列表 |  | [查看](https://cloud.tencent.com/document/api/614/125884) |
| CreateDlcDeliver | 创建DLC投递任务 | 创建DLC投递任务 | [查看](https://cloud.tencent.com/document/api/614/125886) |
| DeleteDlcDeliver | 删除DLC投递任务 |  | [查看](https://cloud.tencent.com/document/api/614/125885) |
| ModifyDlcDeliver | 修改DLC投递任务 |  | [查看](https://cloud.tencent.com/document/api/614/125883) |

## es数据导入任务相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateEsRecharge | 创建es导入任务 |  | [查看](https://cloud.tencent.com/document/api/614/126743) |
| DescribeEsRechargePreview | es导入预览 |  | [查看](https://cloud.tencent.com/document/api/614/126741) |
| ModifyEsRecharge | 修改es导入任务 |  | [查看](https://cloud.tencent.com/document/api/614/126739) |
| DeleteEsRecharge | 删除es导入配置 |  | [查看](https://cloud.tencent.com/document/api/614/126742) |
| DescribeEsRecharges | 获取es导入配置 |  | [查看](https://cloud.tencent.com/document/api/614/126740) |

## Splunk投递相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateSplunkDeliver | 创建Splunk投递任务 |  | [查看](https://cloud.tencent.com/document/api/614/126749) |
| DeleteSplunkDeliver | 删除Splunk投递任务 |  | [查看](https://cloud.tencent.com/document/api/614/126748) |
| DescribeSplunkDelivers | 获取Splunk投递任务列表 |  | [查看](https://cloud.tencent.com/document/api/614/126747) |
| DescribeSplunkPreview | Splunk投递任务预览 |  | [查看](https://cloud.tencent.com/document/api/614/126746) |
| ModifySplunkDeliver | 修改splunk任务投递信息 |  | [查看](https://cloud.tencent.com/document/api/614/126745) |

## 资源图谱相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateResourceGraph | 创建资源图谱 |  | [查看](https://cloud.tencent.com/document/api/614/137648) |
| DeleteResourceGraph | 删除资源图谱 |  | [查看](https://cloud.tencent.com/document/api/614/137647) |
| DescribeResourceGraphDetail | 查询资源图谱详情 |  | [查看](https://cloud.tencent.com/document/api/614/137646) |
| DescribeResourceGraphs | 查询资源图谱列表 |  | [查看](https://cloud.tencent.com/document/api/614/137644) |
| ModifyResourceGraph | 编辑资源图谱 |  | [查看](https://cloud.tencent.com/document/api/614/137643) |
| DescribeResourceGraphFailureDetail | 查询资源图谱失败详情 |  | [查看](https://cloud.tencent.com/document/api/614/137645) |
| RetryResourceGraph | 重试资源图谱 |  | [查看](https://cloud.tencent.com/document/api/614/137642) |

## 资源图谱-数据接入相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateResourceGraphProductIngestTask | 创建资源图谱的产品接入任务 |  | [查看](https://cloud.tencent.com/document/api/614/137662) |
| DescribeResourceGraphProductIngestTaskDetail | 查询资源图谱的产品接入任务详情 | 查询腾讯云日志服务（CLS）中单个云产品接入任务的详情 | [查看](https://cloud.tencent.com/document/api/614/137659) |
| DescribeResourceGraphProductIngestTaskList | 查询资源图谱的产品接入任务列表 |  | [查看](https://cloud.tencent.com/document/api/614/137658) |
| ModifyResourceGraphProductIngestTask | 编辑资源图谱的产品接入任务 |  | [查看](https://cloud.tencent.com/document/api/614/137656) |
| DeleteResourceGraphProductIngestTask | 删除资源图谱的产品接入任务 |  | [查看](https://cloud.tencent.com/document/api/614/137661) |
| DescribeResourceGraphIngestTaskFailureDetail | 查询资源图谱接入任务失败详情 |  | [查看](https://cloud.tencent.com/document/api/614/137660) |
| DescribeResourceGraphTkeClusterStatus | 查询资源图谱tke集群接入状态 | 查询TKE集群接入状态 | [查看](https://cloud.tencent.com/document/api/614/137657) |
| RetryResourceGraphProductIngestTask | 重试资源图谱接入任务 |  | [查看](https://cloud.tencent.com/document/api/614/137655) |

## 资源图谱-资源视图相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| DescribeResourceGraphEntities | 查询实体列表 |  | [查看](https://cloud.tencent.com/document/api/614/137653) |
| DescribeResourceGraphEntityDependency | 查询实体依赖拓扑 |  | [查看](https://cloud.tencent.com/document/api/614/137652) |
| DescribeResourceGraphEntityDetail | 查询实体详情 |  | [查看](https://cloud.tencent.com/document/api/614/137651) |
| ModifyResourceGraphEntityTopicsRelation | 修改资源图谱实体与日志主题关系 |  | [查看](https://cloud.tencent.com/document/api/614/137650) |

## Agent可观测相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateAgentApplication | 创建Agent应用 | 创建Agent应用默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/134210) |
| DeleteAgentApplication | 删除Agent应用 | 删除Agent应用默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/134209) |
| ModifyAgentApplication | 修改Agent应用 | 修改Agent应用默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/134207) |
| DescribeAgentApplications | 获取Agent应用列表 |  | [查看](https://cloud.tencent.com/document/api/614/134208) |

## OpenClaw相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| OpenClawService | 创建OpenClaw服务 | 创建OpenClaw依赖的资源与索引默认接口请求频率限制：200次/秒 | [查看](https://cloud.tencent.com/document/api/614/129456) |

## 跨账号投递相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateCLSDeliverTask | 新建CLS投递任务 |  | [查看](https://cloud.tencent.com/document/api/614/138200) |
| DeleteCLSDeliverTask | 删除CLS投递任务 |  | [查看](https://cloud.tencent.com/document/api/614/138199) |
| ModifyCLSDeliverTask | 修改CLS投递任务 |  | [查看](https://cloud.tencent.com/document/api/614/138197) |
| DescribeCLSDeliverTasks | 获取CLS投递任务列表 |  | [查看](https://cloud.tencent.com/document/api/614/138198) |

## 查询视图相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| CreateSearchView | 新建查询视图 |  | [查看](https://cloud.tencent.com/document/api/614/130943) |
| DeleteSearchView | 删除查询视图 |  | [查看](https://cloud.tencent.com/document/api/614/130942) |
| ModifySearchView | 修改查询视图 |  | [查看](https://cloud.tencent.com/document/api/614/130940) |
| DescribeSearchViews | 获取查询视图列表 |  | [查看](https://cloud.tencent.com/document/api/614/130941) |

## AWS数据导入相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| SearchS3RechargeInfo | 预览aws导入信息 | 预览AWS S3导入信息 | [查看](https://cloud.tencent.com/document/api/614/134212) |
| CreateS3Recharge | 创建aws导入任务 | 创建aws导入任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/134216) |
| ModifyS3Recharge | 修改aws导入任务 | 修改aws导入任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/134213) |
| DeleteS3Recharge | 删除aws导入任务 | 删除aws导入任务默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/134215) |
| DescribeS3Recharges | 获取aws导入配置 | 获取cos导入配置默认接口请求频率限制：20次/秒 | [查看](https://cloud.tencent.com/document/api/614/134214) |

## 网络应用相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| DescribeNetworkApplicationDetail | 获取网络应用详情 |  | [查看](https://cloud.tencent.com/document/api/614/129004) |
| DescribeNetworkApplications | 获取网络应用列表 | 获取网络应用列表 | [查看](https://cloud.tencent.com/document/api/614/129003) |
| CreateNetworkApplication | 创建网络应用 |  | [查看](https://cloud.tencent.com/document/api/614/129006) |
| DeleteNetworkApplication | 删除网络应用 | 删除网络应用 | [查看](https://cloud.tencent.com/document/api/614/129005) |
| ModifyNetworkApplication | 修改网络应用 |  | [查看](https://cloud.tencent.com/document/api/614/129002) |

## 日志修改及删除相关接口

| 接口 | 中文名 | 用途 | 链接 |
| --- | --- | --- | --- |
| DeleteLog | 删除日志 |  | [查看](https://cloud.tencent.com/document/api/614/135612) |
| ModifyLog | 修改日志 |  | [查看](https://cloud.tencent.com/document/api/614/135611) |
