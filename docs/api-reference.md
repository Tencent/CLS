---
title: API 参考
question: CLS 有哪些 API？完整接口清单在哪？
outputs: ["按分类的 API 索引与官网链接"]
official: https://cloud.tencent.com/document/api/614/56480
verified: 2026-12-07
tags: [api]
status: ga
---

# API 参考

CLS 开放 API 全量索引，共 40 个分类、231 个接口。参数与数据结构见各接口的官网链接。

> 签名与调用方式见 `docs/api-cheatsheet.md`；机器可读索引见 `schemas/api-index.json`。


## 主题管理相关接口

- [CreateTopic](https://cloud.tencent.com/api/614/56456)
- [ModifyTopic](https://cloud.tencent.com/api/614/56453)
- [DeleteTopic](https://cloud.tencent.com/api/614/56455)
- [DescribeTopics](https://cloud.tencent.com/api/614/56454)

## 日志集管理相关接口

- [CreateLogset](https://cloud.tencent.com/api/614/58626)
- [DeleteLogset](https://cloud.tencent.com/api/614/58625)
- [ModifyLogset](https://cloud.tencent.com/api/614/58623)
- [DescribeLogsets](https://cloud.tencent.com/api/614/58624)

## 索引相关接口

- [CreateIndex](https://cloud.tencent.com/api/614/56445)
- [DeleteIndex](https://cloud.tencent.com/api/614/56444)
- [ModifyIndex](https://cloud.tencent.com/api/614/56442)
- [DescribeIndex](https://cloud.tencent.com/api/614/56443)
- [CreateRebuildIndexTask](https://cloud.tencent.com/api/614/127536)
- [CancelRebuildIndexTask](https://cloud.tencent.com/api/614/127537)
- [EstimateRebuildIndexTask](https://cloud.tencent.com/api/614/127534)
- [DescribeRebuildIndexTasks](https://cloud.tencent.com/api/614/127535)

## 仪表盘订阅相关接口

- [CreateDashboardSubscribe](https://cloud.tencent.com/api/614/105781)
- [DeleteDashboardSubscribe](https://cloud.tencent.com/api/614/105780)
- [ModifyDashboardSubscribe](https://cloud.tencent.com/api/614/105778)
- [DescribeDashboardSubscribes](https://cloud.tencent.com/api/614/105779)
- [SearchDashboardSubscribe](https://cloud.tencent.com/api/614/105777)

## 主题分区(已废弃)相关接口

- [DescribePartitions](https://cloud.tencent.com/api/614/56470)
- [SplitPartition](https://cloud.tencent.com/api/614/56468)
- [MergePartition](https://cloud.tencent.com/api/614/56469)

## 机器组相关接口

- [CreateMachineGroup](https://cloud.tencent.com/api/614/56440)
- [DeleteMachineGroup](https://cloud.tencent.com/api/614/56439)
- [ModifyMachineGroup](https://cloud.tencent.com/api/614/56436)
- [DescribeMachineGroups](https://cloud.tencent.com/api/614/56438)
- [DescribeMachines](https://cloud.tencent.com/api/614/56437)
- [AddMachineGroupInfo](https://cloud.tencent.com/api/614/82425)
- [DeleteMachineGroupInfo](https://cloud.tencent.com/api/614/82424)

## Agent采集相关接口

- [DescribeAgentConfigs](https://cloud.tencent.com/api/614/134205)

## 日志采集配置相关接口

- [CreateConfig](https://cloud.tencent.com/api/614/58620)
- [DeleteConfig](https://cloud.tencent.com/api/614/58619)
- [ModifyConfig](https://cloud.tencent.com/api/614/58614)
- [DescribeConfigs](https://cloud.tencent.com/api/614/58616)
- [ApplyConfigToMachineGroup](https://cloud.tencent.com/api/614/58621)
- [DeleteConfigFromMachineGroup](https://cloud.tencent.com/api/614/58618)
- [DescribeConfigMachineGroups](https://cloud.tencent.com/api/614/58617)
- [DescribeMachineGroupConfigs](https://cloud.tencent.com/api/614/58615)
- [DeleteConfigExtra](https://cloud.tencent.com/api/614/71165)
- [DescribeConfigExtras](https://cloud.tencent.com/api/614/71164)
- [CreateConfigExtra](https://cloud.tencent.com/api/614/71166)
- [ModifyConfigExtra](https://cloud.tencent.com/api/614/71163)

## 日志相关接口

- [SearchLog](https://cloud.tencent.com/api/614/56447)
- [DescribeLogHistogram](https://cloud.tencent.com/api/614/71726)
- [DescribeLogContext](https://cloud.tencent.com/api/614/56448)
- [UploadLog](https://cloud.tencent.com/api/614/59470)
- [CreateExport](https://cloud.tencent.com/api/614/56451)
- [DeleteExport](https://cloud.tencent.com/api/614/56450)
- [DescribeExports](https://cloud.tencent.com/api/614/56449)
- [GetMetricLabelValues](https://cloud.tencent.com/api/614/126717)

## 指标采集配置相关接口

- [CreateHostMetricConfig](https://cloud.tencent.com/api/614/126735)
- [CreateMetricConfig](https://cloud.tencent.com/api/614/126734)
- [DeleteHostMetricConfig](https://cloud.tencent.com/api/614/126733)
- [ModifyHostMetricConfig](https://cloud.tencent.com/api/614/126726)
- [DeleteMetricConfig](https://cloud.tencent.com/api/614/126732)
- [ModifyMetricConfig](https://cloud.tencent.com/api/614/126725)
- [DescribeClusterBaseMetricConfigs](https://cloud.tencent.com/api/614/126731)
- [DescribeClusterMetricConfigs](https://cloud.tencent.com/api/614/126730)
- [DescribeHostMetricConfigs](https://cloud.tencent.com/api/614/126729)
- [DescribeTopicBaseMetricConfigs](https://cloud.tencent.com/api/614/126728)
- [DescribeTopicMetricConfigs](https://cloud.tencent.com/api/614/126727)

## 指标相关接口

- [QueryMetric](https://cloud.tencent.com/api/614/98729)
- [QueryRangeMetric](https://cloud.tencent.com/api/614/98728)
- [DeleteRecordingRuleTask](https://cloud.tencent.com/api/614/131369)
- [DeleteRecordingRuleYamlTask](https://cloud.tencent.com/api/614/131368)
- [DescribeRecordingRuleTask](https://cloud.tencent.com/api/614/131367)
- [DescribeRecordingRuleYamlTask](https://cloud.tencent.com/api/614/131366)
- [ModifyRecordingRuleTask](https://cloud.tencent.com/api/614/131365)
- [CreateRecordingRuleTask](https://cloud.tencent.com/api/614/131371)
- [CreateRecordingRuleYamlTask](https://cloud.tencent.com/api/614/131370)
- [ModifyRecordingRuleYamlTask](https://cloud.tencent.com/api/614/131364)

## 服务相关接口

- [OpenClsService](https://cloud.tencent.com/api/614/132611)
- [GetClsService](https://cloud.tencent.com/api/614/132612)

## 告警策略相关接口

- [CreateAlarm](https://cloud.tencent.com/api/614/56466)
- [ModifyAlarm](https://cloud.tencent.com/api/614/56459)
- [DeleteAlarm](https://cloud.tencent.com/api/614/56464)
- [DescribeAlarms](https://cloud.tencent.com/api/614/56461)
- [CreateAlarmNotice](https://cloud.tencent.com/api/614/56465)
- [CreateAlarmShield](https://cloud.tencent.com/api/614/103652)
- [DeleteAlarmShield](https://cloud.tencent.com/api/614/103651)
- [ModifyAlarmShield](https://cloud.tencent.com/api/614/103649)
- [CreateNoticeContent](https://cloud.tencent.com/api/614/111716)
- [CreateWebCallback](https://cloud.tencent.com/api/614/115231)
- [DeleteAlarmNotice](https://cloud.tencent.com/api/614/56463)
- [DeleteNoticeContent](https://cloud.tencent.com/api/614/111715)
- [DeleteWebCallback](https://cloud.tencent.com/api/614/115230)
- [ModifyAlarmNotice](https://cloud.tencent.com/api/614/56458)
- [ModifyNoticeContent](https://cloud.tencent.com/api/614/111713)
- [ModifyWebCallback](https://cloud.tencent.com/api/614/115228)
- [DescribeAlarmNotices](https://cloud.tencent.com/api/614/56462)
- [DescribeNoticeContents](https://cloud.tencent.com/api/614/111714)
- [DescribeWebCallbacks](https://cloud.tencent.com/api/614/115229)
- [DescribeAlertRecordHistory](https://cloud.tencent.com/api/614/90291)
- [GetAlarmLog](https://cloud.tencent.com/api/614/56460)
- [DescribeAlarmShields](https://cloud.tencent.com/api/614/103650)

## 数据加工相关接口

- [DeleteDataTransform](https://cloud.tencent.com/api/614/72183)
- [CheckFunction](https://cloud.tencent.com/api/614/101381)
- [CreateDataTransform](https://cloud.tencent.com/api/614/72184)
- [DescribeDataTransformInfo](https://cloud.tencent.com/api/614/72182)
- [ModifyDataTransform](https://cloud.tencent.com/api/614/72181)

## 控制台定制相关接口

- [CreateConsole](https://cloud.tencent.com/api/614/129856)
- [DeleteConsole](https://cloud.tencent.com/api/614/129855)
- [ModifyConsole](https://cloud.tencent.com/api/614/129853)
- [CreateMetricSubscribe](https://cloud.tencent.com/api/614/126723)
- [DeleteMetricSubscribe](https://cloud.tencent.com/api/614/126722)
- [DescribeMetricSubscribePreview](https://cloud.tencent.com/api/614/126720)
- [ModifyMetricSubscribe](https://cloud.tencent.com/api/614/126718)
- [DescribeMetricCorrectDimension](https://cloud.tencent.com/api/614/126721)
- [DescribeMetricSubscribes](https://cloud.tencent.com/api/614/126719)
- [DescribeConsoles](https://cloud.tencent.com/api/614/129854)
- [CreateConsoleSharing](https://cloud.tencent.com/api/614/109800)
- [DeleteConsoleSharing](https://cloud.tencent.com/api/614/109799)
- [DescribeConsoleSharingList](https://cloud.tencent.com/api/614/109798)
- [ModifyConsoleSharing](https://cloud.tencent.com/api/614/109797)

## Kafka协议消费相关接口

- [CloseKafkaConsumer](https://cloud.tencent.com/api/614/72340)
- [DescribeKafkaConsumerGroupDetail](https://cloud.tencent.com/api/614/123312)
- [DescribeKafkaConsumerGroupList](https://cloud.tencent.com/api/614/123311)
- [ModifyKafkaConsumer](https://cloud.tencent.com/api/614/95720)
- [ModifyKafkaConsumerGroupOffset](https://cloud.tencent.com/api/614/123310)
- [OpenKafkaConsumer](https://cloud.tencent.com/api/614/72339)
- [DescribeKafkaConsumerPreview](https://cloud.tencent.com/api/614/126751)
- [DescribeKafkaConsumerTopics](https://cloud.tencent.com/api/614/126750)
- [DescribeKafkaConsumer](https://cloud.tencent.com/api/614/95719)

## 投递CKafka任务相关接口

- [CreateConsumer](https://cloud.tencent.com/api/614/66228)
- [DeleteConsumer](https://cloud.tencent.com/api/614/66227)
- [DescribeConsumerPreview](https://cloud.tencent.com/api/614/126737)
- [DescribeConsumers](https://cloud.tencent.com/api/614/126736)
- [ModifyConsumer](https://cloud.tencent.com/api/614/66225)
- [DescribeConsumer](https://cloud.tencent.com/api/614/66226)

## Kafka数据订阅相关接口

- [DescribeKafkaRecharges](https://cloud.tencent.com/api/614/94446)
- [CreateKafkaRecharge](https://cloud.tencent.com/api/614/94448)
- [ModifyKafkaRecharge](https://cloud.tencent.com/api/614/94445)
- [DeleteKafkaRecharge](https://cloud.tencent.com/api/614/94447)
- [PreviewKafkaRecharge](https://cloud.tencent.com/api/614/94444)
- [CheckRechargeKafkaServer](https://cloud.tencent.com/api/614/94449)

## 投递COS任务相关接口

- [CreateShipper](https://cloud.tencent.com/api/614/58747)
- [DeleteShipper](https://cloud.tencent.com/api/614/58746)
- [DescribeShipperTasks](https://cloud.tencent.com/api/614/58745)
- [DescribeShippers](https://cloud.tencent.com/api/614/58744)
- [ModifyShipper](https://cloud.tencent.com/api/614/58743)
- [RetryShipperTask](https://cloud.tencent.com/api/614/58742)

## 仪表盘相关接口

- [DeleteDashboard](https://cloud.tencent.com/api/614/127510)
- [DescribeDashboards](https://cloud.tencent.com/api/614/95636)
- [CreateDashboard](https://cloud.tencent.com/api/614/127511)
- [ModifyDashboard](https://cloud.tencent.com/api/614/127509)

## 投递SCF任务相关接口

- [CreateDeliverCloudFunction](https://cloud.tencent.com/api/614/101967)

## 定时SQL分析相关接口

- [DeleteScheduledSql](https://cloud.tencent.com/api/614/95520)
- [DescribeScheduledSqlInfo](https://cloud.tencent.com/api/614/95519)
- [CreateScheduledSql](https://cloud.tencent.com/api/614/95138)
- [ModifyScheduledSql](https://cloud.tencent.com/api/614/95518)

## COS数据导入任务相关接口

- [SearchCosRechargeInfo](https://cloud.tencent.com/api/614/97126)
- [CreateCosRecharge](https://cloud.tencent.com/api/614/88100)
- [DeleteCosRecharge](https://cloud.tencent.com/api/614/117835)
- [ModifyCosRecharge](https://cloud.tencent.com/api/614/88098)
- [DescribeCosRecharges](https://cloud.tencent.com/api/614/88099)

## RemoteWrite相关接口

- [DescribeRemoteWriteTasks](https://cloud.tencent.com/api/614/134201)
- [DeleteRemoteWriteTask](https://cloud.tencent.com/api/614/134202)
- [CreateRemoteWriteTask](https://cloud.tencent.com/api/614/134203)
- [ModifyRemoteWriteTask](https://cloud.tencent.com/api/614/134200)

## 云产品接入相关接口

- [DescribeCloudProductLogTasks](https://cloud.tencent.com/api/614/117419)
- [CreateCloudProductLogCollection](https://cloud.tencent.com/api/614/117421)
- [DeleteCloudProductLogCollection](https://cloud.tencent.com/api/614/117420)
- [ModifyCloudProductLogCollection](https://cloud.tencent.com/api/614/117418)

## 统一消费相关接口

- [CommitConsumerOffsets](https://cloud.tencent.com/api/614/126716)
- [CreateConsumerGroup](https://cloud.tencent.com/api/614/126715)
- [DeleteConsumerGroup](https://cloud.tencent.com/api/614/126714)
- [DescribeConsumerGroups](https://cloud.tencent.com/api/614/126713)
- [DescribeConsumerOffsets](https://cloud.tencent.com/api/614/126712)
- [ModifyConsumerGroup](https://cloud.tencent.com/api/614/126711)
- [SendConsumerHeartbeat](https://cloud.tencent.com/api/614/126710)

## AI相关接口

- [ChatCompletions](https://cloud.tencent.com/api/614/130043)

## 投递DLC任务相关接口

- [DescribeDlcDelivers](https://cloud.tencent.com/api/614/125884)
- [CreateDlcDeliver](https://cloud.tencent.com/api/614/125886)
- [DeleteDlcDeliver](https://cloud.tencent.com/api/614/125885)
- [ModifyDlcDeliver](https://cloud.tencent.com/api/614/125883)

## es数据导入任务相关接口

- [CreateEsRecharge](https://cloud.tencent.com/api/614/126743)
- [DescribeEsRechargePreview](https://cloud.tencent.com/api/614/126741)
- [ModifyEsRecharge](https://cloud.tencent.com/api/614/126739)
- [DeleteEsRecharge](https://cloud.tencent.com/api/614/126742)
- [DescribeEsRecharges](https://cloud.tencent.com/api/614/126740)

## Splunk投递相关接口

- [CreateSplunkDeliver](https://cloud.tencent.com/api/614/126749)
- [DeleteSplunkDeliver](https://cloud.tencent.com/api/614/126748)
- [DescribeSplunkDelivers](https://cloud.tencent.com/api/614/126747)
- [DescribeSplunkPreview](https://cloud.tencent.com/api/614/126746)
- [ModifySplunkDeliver](https://cloud.tencent.com/api/614/126745)

## 资源图谱相关接口

- [CreateResourceGraph](https://cloud.tencent.com/api/614/137648)
- [DeleteResourceGraph](https://cloud.tencent.com/api/614/137647)
- [DescribeResourceGraphDetail](https://cloud.tencent.com/api/614/137646)
- [DescribeResourceGraphs](https://cloud.tencent.com/api/614/137644)
- [ModifyResourceGraph](https://cloud.tencent.com/api/614/137643)
- [DescribeResourceGraphFailureDetail](https://cloud.tencent.com/api/614/137645)
- [RetryResourceGraph](https://cloud.tencent.com/api/614/137642)

## 资源图谱-数据接入相关接口

- [CreateResourceGraphProductIngestTask](https://cloud.tencent.com/api/614/137662)
- [DescribeResourceGraphProductIngestTaskDetail](https://cloud.tencent.com/api/614/137659)
- [DescribeResourceGraphProductIngestTaskList](https://cloud.tencent.com/api/614/137658)
- [ModifyResourceGraphProductIngestTask](https://cloud.tencent.com/api/614/137656)
- [DeleteResourceGraphProductIngestTask](https://cloud.tencent.com/api/614/137661)
- [DescribeResourceGraphIngestTaskFailureDetail](https://cloud.tencent.com/api/614/137660)
- [DescribeResourceGraphTkeClusterStatus](https://cloud.tencent.com/api/614/137657)
- [RetryResourceGraphProductIngestTask](https://cloud.tencent.com/api/614/137655)

## 资源图谱-资源视图相关接口

- [DescribeResourceGraphEntities](https://cloud.tencent.com/api/614/137653)
- [DescribeResourceGraphEntityDependency](https://cloud.tencent.com/api/614/137652)
- [DescribeResourceGraphEntityDetail](https://cloud.tencent.com/api/614/137651)
- [ModifyResourceGraphEntityTopicsRelation](https://cloud.tencent.com/api/614/137650)

## Agent可观测相关接口

- [CreateAgentApplication](https://cloud.tencent.com/api/614/134210)
- [DeleteAgentApplication](https://cloud.tencent.com/api/614/134209)
- [ModifyAgentApplication](https://cloud.tencent.com/api/614/134207)
- [DescribeAgentApplications](https://cloud.tencent.com/api/614/134208)

## OpenClaw相关接口

- [OpenClawService](https://cloud.tencent.com/api/614/129456)

## 跨账号投递相关接口

- [CreateCLSDeliverTask](https://cloud.tencent.com/api/614/138200)
- [DeleteCLSDeliverTask](https://cloud.tencent.com/api/614/138199)
- [ModifyCLSDeliverTask](https://cloud.tencent.com/api/614/138197)
- [DescribeCLSDeliverTasks](https://cloud.tencent.com/api/614/138198)

## 查询视图相关接口

- [CreateSearchView](https://cloud.tencent.com/api/614/130943)
- [DeleteSearchView](https://cloud.tencent.com/api/614/130942)
- [ModifySearchView](https://cloud.tencent.com/api/614/130940)
- [DescribeSearchViews](https://cloud.tencent.com/api/614/130941)

## AWS数据导入相关接口

- [SearchS3RechargeInfo](https://cloud.tencent.com/api/614/134212)
- [CreateS3Recharge](https://cloud.tencent.com/api/614/134216)
- [ModifyS3Recharge](https://cloud.tencent.com/api/614/134213)
- [DeleteS3Recharge](https://cloud.tencent.com/api/614/134215)
- [DescribeS3Recharges](https://cloud.tencent.com/api/614/134214)

## 网络应用相关接口

- [DescribeNetworkApplicationDetail](https://cloud.tencent.com/api/614/129004)
- [DescribeNetworkApplications](https://cloud.tencent.com/api/614/129003)
- [CreateNetworkApplication](https://cloud.tencent.com/api/614/129006)
- [DeleteNetworkApplication](https://cloud.tencent.com/api/614/129005)
- [ModifyNetworkApplication](https://cloud.tencent.com/api/614/129002)

## 日志修改及删除相关接口

- [DeleteLog](https://cloud.tencent.com/api/614/135612)
- [ModifyLog](https://cloud.tencent.com/api/614/135611)
