#!/usr/bin/env python3
"""推送前校验: QX/SR 分流格式、图标清单、配置自引用链接、密钥泄漏。"""
import json, pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
errors = []
QX_TYPES = {"host","host-suffix","host-keyword","host-wildcard","ip-cidr","ip6-cidr","geoip","user-agent","ip-asn"}
QX_POLICIES = {"direct","proxy","reject","苹果服务","苹果AI","谷歌服务","OpenAI","Claude","Gemini","Telegram","Muse","侧载下载","狮城节点","国内媒体","国外媒体","国外网站","黑白名单"}
SR_TYPES = {"DOMAIN","DOMAIN-SUFFIX","DOMAIN-KEYWORD","IP-CIDR","IP-CIDR6","GEOIP","USER-AGENT"}

for f in sorted((root/"filter/QuantumultX").glob("*.list")):
    seen=set()
    for i,ln in enumerate(f.read_text().splitlines(),1):
        s=ln.strip()
        if not s or s.startswith(("#",";","//")): continue
        p=[x.strip() for x in s.split(",")]
        if p[0]=="final": errors.append(f"{f.name}:{i} final 应保留在本地配置"); continue
        if len(p)<3 or p[0].lower() not in QX_TYPES: errors.append(f"{f.name}:{i} 格式不合规: {s}"); continue
        if p[2] not in QX_POLICIES: errors.append(f"{f.name}:{i} 未知策略 {p[2]}")
        k=(p[0].lower(),p[1].lower())
        if k in seen: errors.append(f"{f.name}:{i} 重复规则: {s}")
        seen.add(k)

for f in sorted((root/"filter/Shadowrocket").glob("*.list")):
    seen=set()
    for i,ln in enumerate(f.read_text().splitlines(),1):
        s=ln.strip()
        if not s or s.startswith(("#",";","//")): continue
        p=[x.strip() for x in s.split(",")]
        if len(p)!=2 or p[0] not in SR_TYPES: errors.append(f"SR {f.name}:{i} 应为 类型,值 两段: {s}"); continue
        k=(p[0],p[1].lower())
        if k in seen: errors.append(f"SR {f.name}:{i} 重复规则: {s}")
        seen.add(k)

manifest=json.loads((root/"icons/icons.json").read_text())
for icon in manifest["icons"]:
    if not icon["url"].startswith("https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/icon/qure/"):
        errors.append(f"icons.json {icon['name']} 应引用 blackmatrix7 icon/qure")
    if not icon["url"].endswith("/"+icon["name"]): errors.append(f"icons.json {icon['name']} url 与文件名不一致")
if list((root/"icons").glob("*.png")): errors.append("icons/ 不应存放自制图标 PNG")

# 配置里指向本仓库的 raw 链接必须对应真实文件
for cfg in (root/"config").glob("*.conf"):
    for m in re.finditer(r"raw\.githubusercontent\.com/HHYWYH/QX-Personal/main/([^\s,]+)", cfg.read_text()):
        if not (root/m.group(1)).exists(): errors.append(f"{cfg.name} 引用了不存在的 {m.group(1)}")

SECRET=re.compile(r"(password\s*=|passphrase\s*=\s*\S|BEGIN .*PRIVATE KEY|token=[A-Za-z0-9_-]{8,})")
for f in root.rglob("*"):
    if f.is_file() and f.suffix in {".list",".conf",".md",".json",".py",".sgmodule"} and f.name!="validate.py":
        if SECRET.search(f.read_text(errors="ignore")): errors.append(f"{f.relative_to(root)} 疑似含密钥, 禁止入库")

if errors:
    print("\n".join("✗ "+e for e in errors)); sys.exit(1)
print("✓ 全部校验通过")
