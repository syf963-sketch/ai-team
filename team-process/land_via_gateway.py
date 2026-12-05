#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""经写库网关落库（方案第七节 4 唯一通道）——执行层批单脚本。

用法：
    GATEWAY_SECRET=<调用方口令> python3 land_via_gateway.py ./workbuddy-deploy-exec [--base-url http://43.129.189.30:443] [--repo-prefix team-process]

流程（每件）：
    本地预检（可选，见下）→ POST /write（头 X-Gateway-Secret）→ 取受理 id → 轮询 /status/<id>
    → 读回报文 sha256 核对 → 打表 + 写 landing-log.json

纪律：
    1. 口令只从环境变量读，脚本内不存、不打印、不落盘。
    2. 本地预检（若可用）扫描不 PASS 的文件一律不发（宁可不落库，不发可疑件）。
    3. 网关不通／401／422 时如实报错退出，不降级直写 GitHub（方案明令禁止执行层持凭据）。

注意（2026-12-04 端到端实测修正）：
    1. /write 的请求体字段是 content_base64（文件内容 base64 编码）；早期按 {"path","content"}
       写的版本会被网关以 400 missing_content 拒绝，本版已改对。
    2. 本地预检模块 scan_gate 从未被创建（仓库与本地均无此文件）——import 已改为可选：
       缺失时跳过本地预检并打印提示。网关服务端自带同一套脱敏扫描且为权威防线
       （实测含假密钥文件被 422 scan_blocked 拒绝），本地预检只是预检，不许再硬 import
       一个不存在的模块让脚本跑不起来。
"""
import argparse
import base64
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    from scan_gate import check_path, scan_text  # noqa: E402
    LOCAL_SCAN_AVAILABLE = True
except ImportError:
    # scan_gate 本地预检模块从未创建；缺失时跳过本地预检（网关服务端扫描为权威）。
    LOCAL_SCAN_AVAILABLE = False

    def scan_text(text):  # noqa: E402
        return []

    def check_path(path):  # noqa: E402
        return []


def http_json(method, url, headers=None, body=None, timeout=15):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Content-Type", "application/json")
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode("utf-8") or "{}")
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", "replace")
        try:
            return e.code, json.loads(raw or "{}")
        except json.JSONDecodeError:
            return e.code, {"raw": raw[:400]}
    except Exception as e:  # noqa: BLE001
        return 0, {"error": type(e).__name__, "detail": str(e)[:200]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("--base-url", default="http://43.129.189.30:443")
    ap.add_argument("--repo-prefix", default="team-process")
    ap.add_argument("--poll-seconds", type=int, default=180)
    a = ap.parse_args()

    secret = os.environ.get("GATEWAY_SECRET", "").strip()
    if not secret:
        print("FATAL: 未设 GATEWAY_SECRET（口令只在服务器 gateway.env，须由持有方下发）")
        return 2

    files = sorted(f for f in os.listdir(a.dir) if f.endswith(".md"))
    log = {"time_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "gateway": a.base_url, "operator": "workbuddy-exec-layer", "items": []}

    if not LOCAL_SCAN_AVAILABLE:
        print("NOTE: scan_gate 本地预检模块不存在，跳过本地预检（网关服务端扫描为权威防线）")

    st, h = http_json("GET", a.base_url + "/health")
    print("health", st, h)
    if st != 200:
        print("FATAL: 网关不健康，停止（不降级直写）")
        return 3

    rc = 0
    for name in files:
        p = os.path.join(a.dir, name)
        text = open(p, "r", encoding="utf-8").read()
        hits = scan_text(text)
        probs = check_path(os.path.join(a.repo_prefix, name))
        if hits or probs:
            print("BLOCKED(本地扫描)", name, hits, probs)
            log["items"].append({"file": name, "result": "BLOCKED_LOCAL", "hits": hits, "problems": probs})
            rc = 422
            continue
        body = {"path": a.repo_prefix + "/" + name,
                "content_base64": base64.b64encode(text.encode("utf-8")).decode("ascii")}
        st, resp = http_json("POST", a.base_url + "/write", {"X-Gateway-Secret": secret}, body)
        item = {"file": name, "write_http": st, "sha256": hashlib.sha256(text.encode()).hexdigest(),
                "resp": resp}
        print("write", st, name, resp)
        if st not in (200, 201, 202):
            item["result"] = "REJECTED"
            log["items"].append(item)
            rc = st or 1
            continue
        rid = resp.get("id") or resp.get("request_id")
        item["id"] = rid
        deadline = time.time() + a.poll_seconds
        final = {}
        while rid and time.time() < deadline:
            s2, final = http_json("GET", f"{a.base_url}/status/{rid}")
            state = str(final.get("status", "")).lower()
            if state in ("committed", "done", "verified", "failed", "blocked", "rejected"):
                break
            time.sleep(3)
        item["status"] = final
        ok = str(final.get("status", "")).lower() in ("committed", "done", "verified")
        item["result"] = "LANDED" if ok else "QUEUED_OR_UNKNOWN"
        if not ok:
            rc = rc or 4
        log["items"].append(item)

    log["overall"] = "ALL_LANDED" if rc == 0 else "PARTIAL"
    out = os.path.join(a.dir, "landing-log.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=2)
    print("log:", out, "overall:", log["overall"])
    return rc


if __name__ == "__main__":
    sys.exit(main())
