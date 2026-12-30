# Shadowrocket 补充分流规则

本仓库保存 2026-12-30 整理的静态补充规则，按服务分类。主规则由客户端独立订阅。这里的列表只有匹配条件，分流策略由客户端指定。

示例

```ini
RULE-SET,https://raw.githubusercontent.com/LowBiu/shadowrocket-rules/main/rules/GitHub.list,PROXY
```

## 来源与修改

源自 [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) 的 rule/Shadowrocket 同名列表和 rule/QuantumultX/Apple/Apple.list。保留部分条目，转换 Apple 规则格式，删除策略字段和重复项。原项目已归档。文件按 GPL-2.0 分发，见 LICENSE。

直接编辑 rules 下对应的 .list 文件即可维护补充规则。客户端刷新后获取变更。本仓库不自动同步归档项目。
