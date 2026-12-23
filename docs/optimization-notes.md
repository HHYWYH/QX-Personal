# 相对 Matrix-io 配置的优化说明 (2026-12-23)

保留 Matrix-io 的策略组命名 (苹果服务/谷歌服务/国内媒体/国外媒体/国外网站/黑白名单 + 地区组), 现有选择可平滑迁移; 配置文本为个人重写, 大列表仍引用 Matrix-io 上游链接。

1. **个人规则最优先**: 新增 `filter/QuantumultX/personal.list` (Shadowrocket 按策略拆 7 文件) 排在所有上游列表之前。局域网与 SideStore 回环 10.7.0.1 直连, SideStore/GitHub 下载走「侧载下载」, 解决此前规则模式下下载域名被分到直连的 TLS 错误。
2. **新增三个策略组**: 侧载下载、AI服务、支付银行, 默认首选狮城节点。谷歌服务也改为狮城优先。固定新加坡出口, 避免 Antigravity 地区判定、PayPal 风控因出口跳动触发。
3. **补 AI/GitHub 分流**: Matrix 仓库有 OpenAI/Claude/Gemini/GitHub 列表但原配置没引用, 现分别指向 AI服务/侧载下载。
4. **顺序修正**: 苹果服务排到国外网站 (Global) 之前, 避免 Apple 域名被 Global 先抢去代理; LAN/GEOIPCN 仍在最后兜底。
5. **地区正则收紧**: 原「日/美/台/港」单字匹配易误伤 (如「日常」「南美」), 改为城市/全称/代码边界匹配; 自动选择排除剩余流量/到期/官网等信息节点。
6. **隐私**: 关闭原 `geo_location_checker` (http 明文 + 第三方脚本), 需要时取消注释即可。
7. **DNS**: 保留 no-system + DoH (阿里/腾讯), 补 `*.local` 走系统 DNS, 局域网设备名可解析。
8. **图标用 blackmatrix7 备份集**: 策略组图标指向 `blackmatrix7/ios_rule_script/icon/qure` (原作 Koolson/Qure), 不再依赖 Matrix Gallery, 本仓库只留 `icons/icons.json` 清单。AI服务用 Bot.png、侧载下载用 Download.png (该备份集没有 ChatGPT/GitHub 图标)。
9. **重写预置但禁用**: 个人重写 + blackmatrix7 AdvertisingLite 都预置为 `enabled=false`, 确认 MitM 证书与 hostname 后再手动启用。
10. **不镜像上游**: blackmatrix7 有 669 个分类且已归档冻结, 全量抓取只会得到一份不再更新的庞大副本并带来 GPL 义务; 改为链接引用 + 精选目录 (`docs/upstream-catalog.md`), 核心列表用仍在维护的 Matrix-io。

## 迁移步骤

1. 备份现有 QX 配置 (含节点订阅与 MitM 证书, 只存本机)。
2. 导入 `config/QuantumultX.conf`, 把原 `[server_remote]` 订阅与 `[mitm]` 证书段搬过来。
3. 刷新全部资源, 抽查: SideStore 下载、GitHub、Google/Antigravity、ChatGPT/Claude、国内 App、App Store、原神国服。
4. 有问题先切回备份配置, 再逐项排查; 不要在故障时同时改节点和规则。

Shadowrocket 同理导入 `config/Shadowrocket.conf`, 其 `update-url` 已指向本仓库, 后续可通过链接更新配置本身。
