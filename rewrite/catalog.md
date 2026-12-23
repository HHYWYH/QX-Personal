# 重写可选目录 (仅 Quantumult X / Shadowrocket)

来源 blackmatrix7/ios_rule_script (已归档冻结, GPL-2.0), 只引用不镜像。重写需要 MitM 解密, 风险高于分流: 启用前确认 `hostname` 范围, 银行/PayPal/Apple ID 域名永不加入, 出问题先关重写再排查。

| 名称 | Quantumult X | Shadowrocket | 建议 |
|---|---|---|---|
| AdvertisingLite | `https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rewrite/QuantumultX/AdvertisingLite/AdvertisingLite.conf` | `https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rewrite/Shadowrocket/AdvertisingLite/AdvertisingLite.sgmodule` | 可选, 配置里已预置为禁用 |
| Advertising | `https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rewrite/QuantumultX/Advertising/Advertising.conf` | `https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rewrite/Shadowrocket/Advertising/Advertising.sgmodule` | 更激进, 误伤时先关它 |
| AllInOne | `https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rewrite/QuantumultX/AllInOne/AllInOne.conf` | `https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rewrite/Shadowrocket/AllInOne/AllInOne.sgmodule` | 不推荐默认启用, hostname 范围大 |
| BlockHTTPDNS | `https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rewrite/QuantumultX/BlockHTTPDNS/BlockHTTPDNS.conf` | `https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rewrite/Shadowrocket/BlockHTTPDNS/BlockHTTPDNS.sgmodule` | 按需 |
| Redirect / SafeRedirect | `https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rewrite/QuantumultX/SafeRedirect/SafeRedirect.conf` | `https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rewrite/Shadowrocket/SafeRedirect/SafeRedirect.sgmodule` | 按需, 优先 SafeRedirect |
| GetCookie | — | — | 不启用: 涉及账号 Cookie, 风险最高 |
| Upgrade | — | — | 不启用: 强制升级类重写易误伤 |

个人重写在 `rewrite/QuantumultX/personal.conf` 与 `rewrite/Shadowrocket/personal.sgmodule`, 当前无启用规则, 按 App 一条条验证添加。
