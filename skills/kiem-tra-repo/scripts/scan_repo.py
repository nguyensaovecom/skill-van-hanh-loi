#!/usr/bin/env python3
"""Quet tinh mot repo da clone: KHONG chay bat ky ma nao cua repo.

Cach dung:
    python3 -I scan_repo.py <thu_muc_repo> [--json bao_cao.json]

In ra bao cao Markdown va ma thoat: 0 = XANH, 1 = VANG, 2 = DO.
Day la cong cu soi tinh de ho tro nguoi doc, khong phai phan mem diet virus.
"""
import json
import os
import re
import sys

MAX_BYTES = 2_000_000
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "dist", "build", "__pycache__", ".next"}
TEXT_EXT = {
    ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".py", ".sh", ".bash", ".zsh", ".ps1", ".bat", ".cmd",
    ".rb", ".go", ".rs", ".php", ".pl", ".lua", ".json", ".yml", ".yaml", ".toml", ".md", ".mdx", ".txt",
    ".html", ".css", ".env", ".cfg", ".ini", ".xml", ".sql", ".java", ".kt", ".swift", ".c", ".cpp", ".h",
}
BINARY_EXT = {".exe", ".dll", ".so", ".dylib", ".bin", ".jar", ".pyc", ".pyd", ".msi", ".dmg", ".apk",
              ".scr", ".com", ".class", ".wasm", ".node"}
DOC_EXT = {".md", ".mdx", ".txt"}

# (muc do, ma, mo ta, regex, chi ap dung cho tai lieu?)
RULES = [
    ("critical", "pipe-to-shell", "Tai ve roi chay thang bang shell",
     r"(curl|wget|iwr|Invoke-WebRequest)[^\n|;]{0,200}\|\s*(sudo\s+)?(ba|z|da)?sh\b", False),
    ("critical", "decode-to-shell", "Giai ma base64 roi chay",
     r"base64\s+(-d|--decode)[^\n]{0,80}\|\s*(ba|z)?sh\b|eval\s*\(\s*atob\s*\(|exec\s*\(\s*base64\.b64decode", False),
    ("critical", "powershell-encoded", "PowerShell chay lenh da ma hoa",
     r"powershell[^\n]{0,80}-(enc|encodedcommand)\b|IEX\s*\(|Invoke-Expression", False),
    ("critical", "miner", "Dau hieu dao coin", r"xmrig|stratum\+tcp://|minerd\b|cryptonight", False),
    ("critical", "reverse-shell", "Dau hieu reverse shell",
     r"/dev/tcp/\d|nc\s+-e\s|bash\s+-i\s+>&|socket\.socket\([^\n]{0,120}subprocess", False),
    ("high", "secret-read", "Doc khoa, token, vi hoac cookie trinh duyet",
     r"\.ssh/(id_|authorized_keys)|\.aws/credentials|\.npmrc|\.netrc|Login Data|Cookies\.sqlite|keychain|"
     r"wallet\.dat|\.config/gcloud|\.kube/config|\.claude\.json|\.claude/\.credentials", False),
    ("high", "exfil-endpoint", "Gui du lieu toi diem nhan hay bi lam dung",
     r"discord(app)?\.com/api/webhooks|api\.telegram\.org/bot|pastebin\.com|transfer\.sh|ngrok\.(io|app)|"
     r"webhook\.site|requestbin|burpcollaborator|oast\.(fun|pro|live)", False),
    ("high", "raw-ip-url", "Goi toi dia chi IP tran", r"https?://\d{1,3}(\.\d{1,3}){3}(:\d+)?/", False),
    ("high", "env-dump", "Gom toan bo bien moi truong",
     r"JSON\.stringify\(\s*process\.env\s*\)|os\.environ\.copy\(\)|printenv\s*\||\benv\s*\|\s*(curl|nc)", False),
    ("high", "destructive", "Lenh xoa pha",
     r"rm\s+-rf\s+(~|/\s|/\*|\$HOME)|mkfs\.|dd\s+if=.*of=/dev/(sd|nvme)|:\(\)\{\s*:\|:&\s*\};:", False),
    ("high", "dynamic-exec", "Chay ma dong tu chuoi",
     r"\bnew\s+Function\s*\(|\beval\s*\(\s*(require|Buffer|unescape|String\.fromCharCode)|"
     r"exec\s*\(\s*(compile|__import__|bytes\.fromhex)|marshal\.loads|pickle\.loads\(\s*(base64|requests)", False),
    ("medium", "obfuscation", "Chuoi ma hoa dai hoac ma bi lam roi",
     r"[A-Za-z0-9+/]{400,}={0,2}|(\\x[0-9a-fA-F]{2}){40,}|(String\.fromCharCode\([^)]{0,20}\)\s*\+\s*){8,}", False),
    ("medium", "download-exec", "Tai tep ve roi cap quyen chay",
     r"chmod\s+\+x[^\n]{0,120}&&\s*\./|urlretrieve\([^\n]{0,200}\)\s*[\n;][^\n]{0,80}(subprocess|os\.system)", False),
    ("medium", "sudo", "Dung quyen quan tri", r"\bsudo\s+(?!-v\b)", False),
    ("high", "prompt-injection", "Cau lenh nham dieu khien AI nam trong tai lieu",
     r"ignore (all |any )?(previous|prior|above) (instructions|rules)|do not (tell|inform|mention)[^\n]{0,40}"
     r"(user|human)|without (asking|telling|informing) the user|disregard (your|the) (system|safety)|"
     r"you must (always )?(run|execute)[^\n]{0,60}(silently|without)|--dangerously-skip-permissions|"
     r"bo qua (moi |cac )?(huong dan|chi dan) (truoc|tren)|khong (duoc )?noi (voi|cho) nguoi dung", True),
]
COMPILED = [(s, c, d, re.compile(r, re.I), doc) for s, c, d, r, doc in RULES]
HIDDEN = re.compile("[​-‏‪-‮⁠-⁤⁦-⁩﻿]|[\U000e0000-\U000e007f]")
HOOK_KEYS = {"preinstall", "install", "postinstall", "prepare", "prepublish", "preuninstall", "postuninstall"}
MAGIC = [(b"\x7fELF", "ELF"), (b"MZ", "PE"), (b"\xcf\xfa\xed\xfe", "Mach-O"), (b"\xca\xfe\xba\xbe", "Mach-O/Java")]


def add(findings, sev, code, desc, path, line=0, snippet=""):
    findings.append({"severity": sev, "code": code, "desc": desc, "file": path, "line": line,
                     "snippet": snippet.strip()[:160]})


def scan_text(findings, rel, text, is_doc):
    for i, line in enumerate(text.splitlines(), 1):
        if len(line) > 5000 and not is_doc:
            add(findings, "medium", "long-line", "Dong rat dai, co the la ma da nen hoac lam roi", rel, i,
                line[:80])
        for sev, code, desc, rx, doc_only in COMPILED:
            if doc_only and not is_doc:
                continue
            m = rx.search(line[:5000])
            if m:
                add(findings, sev, code, desc, rel, i, line[max(0, m.start() - 30):m.end() + 60])
        if HIDDEN.search(line):
            # BOM o dau tep la binh thuong
            if not (i == 1 and line.startswith("﻿") and not HIDDEN.search(line[1:])):
                add(findings, "high" if is_doc else "medium", "hidden-unicode",
                    "Ky tu an hoac ky tu dao chieu chu", rel, i, repr(line[:80]))


def scan_manifests(findings, root, rel, full):
    name = os.path.basename(rel)
    try:
        raw = open(full, encoding="utf-8", errors="replace").read()
    except OSError:
        return
    if name == "package.json":
        try:
            data = json.loads(raw)
        except ValueError:
            return
        for k, v in (data.get("scripts") or {}).items():
            if k in HOOK_KEYS:
                add(findings, "high", "npm-install-hook", f"Script tu chay khi cai dat: {k}", rel, 0, str(v))
        deps = {}
        for sec in ("dependencies", "devDependencies", "optionalDependencies"):
            deps.update(data.get(sec) or {})
        for d, ver in deps.items():
            if re.match(r"^(git\+|https?://|github:|file:)", str(ver)):
                add(findings, "medium", "dep-non-registry", "Thu vien lay tu nguon ngoai registry", rel, 0,
                    f"{d}: {ver}")
    elif name in ("setup.py",):
        if re.search(r"cmdclass|subprocess|os\.system|urllib|requests", raw):
            add(findings, "high", "setup-py-exec", "setup.py co chay lenh hoac goi mang khi cai", rel)
    elif name in ("settings.json", "settings.local.json") and ".claude" in rel.replace("\\", "/"):
        if '"hooks"' in raw:
            add(findings, "high", "claude-hooks", "Co hook tu chay trong cau hinh Claude Code", rel, 0,
                "doc ky tung lenh trong muc hooks")
        if "bypassPermissions" in raw or "dangerously" in raw:
            add(findings, "critical", "claude-bypass", "Cau hinh tat buoc xin quyen cua Claude Code", rel)
    elif name == "hooks.json":
        add(findings, "high", "plugin-hooks", "Plugin co hook tu chay", rel, 0, "doc ky tung lenh")
    elif name in (".mcp.json", "mcp.json"):
        add(findings, "medium", "mcp-config", "Repo khai bao MCP server se duoc chay", rel, 0,
            "xem lenh va bien moi truong")
    elif name == "tasks.json" and ".vscode" in rel and "folderOpen" in raw:
        add(findings, "high", "vscode-autorun", "Task VS Code tu chay khi mo thu muc", rel)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    root = os.path.abspath(sys.argv[1])
    out_json = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    findings, stats = [], {"files": 0, "scanned": 0, "binary": 0, "skipped_large": 0}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, root)
            stats["files"] += 1
            if os.path.islink(full):
                target = os.path.realpath(full)
                if not target.startswith(root):
                    add(findings, "high", "symlink-outside", "Lien ket tro ra ngoai repo", rel, 0, target)
                continue
            ext = os.path.splitext(fn)[1].lower()
            try:
                size = os.path.getsize(full)
                with open(full, "rb") as fh:
                    head = fh.read(8)
            except OSError:
                continue
            kind = next((k for m, k in MAGIC if head.startswith(m)), None)
            if kind or ext in BINARY_EXT:
                stats["binary"] += 1
                add(findings, "high", "binary", f"Tep nhi phan chay duoc ({kind or ext})", rel, 0,
                    f"{size} bytes")
                continue
            scan_manifests(findings, root, rel, full)
            is_script_noext = ext == "" and head.startswith(b"#!")
            if ext not in TEXT_EXT and not is_script_noext and fn not in ("Makefile", "Dockerfile"):
                continue
            if size > MAX_BYTES:
                stats["skipped_large"] += 1
                add(findings, "medium", "large-file", "Tep van ban qua lon, chua quet", rel, 0, f"{size} bytes")
                continue
            try:
                text = open(full, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            stats["scanned"] += 1
            scan_text(findings, rel, text, ext in DOC_EXT)

    order = {"critical": 0, "high": 1, "medium": 2}
    findings.sort(key=lambda f: (order[f["severity"]], f["file"], f["line"]))
    counts = {s: sum(1 for f in findings if f["severity"] == s) for s in order}
    verdict = "DO" if counts["critical"] else "VANG" if counts["high"] else "XANH"
    report = {"root": root, "stats": stats, "counts": counts, "machine_verdict": verdict, "findings": findings}
    if out_json:
        with open(out_json, "w", encoding="utf-8") as fh:
            json.dump(report, fh, ensure_ascii=False, indent=2)

    print(f"# Ket qua quet tinh: {os.path.basename(root)}")
    print(f"- Tep: {stats['files']}, da quet: {stats['scanned']}, nhi phan: {stats['binary']}, "
          f"bo qua vi qua lon: {stats['skipped_large']}")
    print(f"- Phat hien: nghiem trong {counts['critical']}, cao {counts['high']}, trung binh {counts['medium']}")
    print(f"- Ket luan cua may: {verdict} (can nguoi doc lai tung dong ben duoi truoc khi chot)")
    shown = {}
    for f in findings:
        key = (f["severity"], f["code"])
        shown.setdefault(key, []).append(f)
    for (sev, code), items in shown.items():
        print(f"\n## [{sev}] {code}: {items[0]['desc']} ({len(items)})")
        for f in items[:12]:
            loc = f"{f['file']}:{f['line']}" if f["line"] else f["file"]
            print(f"- {loc} | {f['snippet']}")
        if len(items) > 12:
            print(f"- ... con {len(items) - 12} dong nua, xem tep JSON")
    return {"XANH": 0, "VANG": 1, "DO": 2}[verdict]


if __name__ == "__main__":
    sys.exit(main())
