# QX-Personal

John 个人 Quantumult X / Shadowrocket 资源仓库, 仅个人使用。通过 raw 链接订阅, 仓库更新后客户端按 `update-interval` 自动同步, 也可手动刷新资源。

## 内容

| 路径 | 用途 |
|---|---|
| `config/QuantumultX.conf` | QX 完整个人配置 (基于 Matrix-io 组名优化, 见 `docs/optimization-notes.md`) |
| `config/Shadowrocket.conf` | Shadowrocket 完整个人配置, `update-url` 指向本仓库 |
| `filter/QuantumultX/personal.list` | 个人分流: 局域网/国内/Apple 直连, SideStore/GitHub/AI/谷歌/支付固定狮城出口 |
| `filter/Shadowrocket/*.list` | 同上 Shadowrocket 版, 按策略拆 7 文件 |
| `filter/QuantumultX/reject.list` | 个人拦截 (当前无启用规则) |
| `rewrite/QuantumultX/personal.conf` | 个人重写 QX 版 (当前无启用规则) |
| `rewrite/Shadowrocket/personal.sgmodule` | 个人重写 Shadowrocket 模块 (当前无启用规则) |
| `rewrite/catalog.md` | 上游可选重写目录与风险分级 |
| `docs/upstream-catalog.md` | blackmatrix7 精选分类目录 (仅 QX/Shadowrocket, 链接引用) |
| `docs/optimization-notes.md` | 相对 Matrix-io 配置的优化说明与迁移步骤 |
| `icons/icons.json` | 图标集清单, 图标文件引用 blackmatrix7 的 `icon/qure` 备份集 (原作 Koolson/Qure), 本仓库不存放图标 |
| `scripts/validate.py` | 推送前校验 |

## 订阅链接

- QX 配置: `https://raw.githubusercontent.com/HHYWYH/QX-Personal/main/config/QuantumultX.conf`
- Shadowrocket 配置: `https://raw.githubusercontent.com/HHYWYH/QX-Personal/main/config/Shadowrocket.conf`
- QX 个人分流: `https://raw.githubusercontent.com/HHYWYH/QX-Personal/main/filter/QuantumultX/personal.list`
- QX 个人重写: `https://raw.githubusercontent.com/HHYWYH/QX-Personal/main/rewrite/QuantumultX/personal.conf`
- 图标集: `https://raw.githubusercontent.com/HHYWYH/QX-Personal/main/icons/icons.json`

## 上游与许可

- 策略组命名与核心大列表引用 [Centralmatrix3/Matrix-io](https://github.com/Centralmatrix3/Matrix-io), 配置文本为个人重写优化版。
- 可选分类与重写引用 [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) (GPL-2.0, 已归档冻结), 只链接不镜像。
- 本仓库个人内容仅供个人使用。

## 安全红线

- 不放节点订阅链接、节点密码、MitM 的 `p12`/`passphrase`、任何 token; 这些只留在本机配置。
- 银行 / PayPal / Apple ID / 支付域名永不加入重写 `hostname`。
- 改规则后先跑 `python3 scripts/validate.py` 再推送; 客户端刷新后抽查 SideStore 下载、国内 App、Google/AI 出口。
