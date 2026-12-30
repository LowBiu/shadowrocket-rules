# Shadowrocket 分流规则

每日 03:27 UTC 计划运行 GitHub Actions，也可在 Actions → Refresh rules 手动触发。下载或格式检查失败时保留上次发布的文件。查看 [运行记录](../../actions/workflows/update.yml)。

按下表顺序引用，策略在客户端选择。Media 包含 AI 和流媒体。Spotify 直连优先于后续通用代理。Global 包含 TikTok，ChinaLAN 包含局域网。

| 文件 | 建议策略 |
|---|---|
| rules/Claude.list | Claude 或 PROXY |
| merged/Media.list | PROXY |
| merged/Spotify.list | DIRECT |
| merged/Proxy.list | PROXY |
| merged/Direct.list | DIRECT |
| merged/Global.list | PROXY |
| merged/ChinaLAN.list | DIRECT |

## 维护

直接修改 rules/Claude.list 后刷新客户端。其他补充项改 rules 下对应文件并重新运行工作流。请勿直接改 merged。使用 Python 3 和 curl 在仓库根目录运行 python3 build.py 可重新生成。

[sources.json](sources.json) 按顺序列出 iab0x00/ProxyRules、ACL4SSR/ACL4SSR、hoobnn/fly-rule、LceAn/proxy-filter-rules 和 Loyalsoldier/surge-rules 等上游。保留首次出现的相同规则，部分 IP 条目补充 no-resolve。上游内容沿用各自许可。

除 Claude 外，rules 下的静态补充项来自 [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) 的 rule/Shadowrocket 和 rule/QuantumultX/Apple/Apple.list，2026-12-30 筛选、转换格式、去重并移除策略。该部分按 GPL-2.0 分发，见 LICENSE。
