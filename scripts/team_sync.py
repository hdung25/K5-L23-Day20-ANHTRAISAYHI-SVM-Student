"""Công cụ điều phối làm việc song song & đồng bộ liên tục cho nhóm ANHTRAISAYHI (Day 20 · L2).

Chỉ dùng thư viện chuẩn Python 3.10+. Không thay thế hay bịa số liệu của `svmlab/`.
Giúp Hà Huy Dũng (`dung`) và Triệu Hoàng Hiếu (`hieu`) làm song song không bị merge conflict:
  - Dũng chỉnh trong `work/dung/` và các tệp sở hữu của Dũng
  - Hiếu chỉnh trong `work/hieu/` và các XML sở hữu của Hiếu (`*_hieu.xml`, `*_team-gold.xml`, `prelabel/`)
  - Lệnh `merge` tự gộp `edge_cases`, `qc2_sheet`, `exit_ticket_retro` sang `submission/`
  - Lệnh `sync` tự pull --rebase, kiểm tra an toàn (chặn video/zip/.env/MSSV), commit và push
  - Lệnh `run-reports` tự chạy `scrub`, `check_tracks`, `iaa_video`, `gold_compare` từ XML thật
"""
from __future__ import annotations

import argparse
import csv
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUBMISSION = ROOT / "submission"
WORK = ROOT / "work"

EDGE_HEADER = ["ec_id", "clip", "frame", "description", "choices", "triage", "rule_id", "cr_id", "status"]
QC2_HEADER = ["label_id", "clip", "frame", "track_id", "label", "qc_code", "severity", "rule_id", "ambiguous_pending", "note"]
RULE_ID_RE = re.compile(r"^R-[A-Z0-9]+-\d+$")
FORBIDDEN_SUFFIXES = {".mp4", ".mov", ".avi", ".mkv", ".zip", ".env"}
SENSITIVE_RE = re.compile(r"\b2A2026\d{5}\b", re.IGNORECASE)

REQUIRED_SUBMISSION_FILES = [
    "session.md",
    "guideline_v0.pdf",
    "guideline_v1.pdf",
    "changelog.md",
    "iaa_report.md",
    "prelabel_report.md",
    "edge_cases.csv",
    "qc2_sheet.csv",
    "decision.md",
    "gold_report.md",
    "clip_metadata.csv",
    "present.pdf",
    "exit_ticket_retro.md",
]


def _run(cmd: list[str], *, check: bool = True, capture: bool = False) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        cwd=str(ROOT),
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=capture,
        check=check,
    )


def _read_csv_rows(path: Path, expected_header: list[str]) -> list[dict[str, str]]:
    if not path.is_file():
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            return []
        header = [h.strip() for h in reader.fieldnames]
        if header != expected_header:
            raise ValueError(f"{path.relative_to(ROOT)}: sai header {header}, cần {expected_header}")
        rows = []
        for raw in reader:
            cleaned = {k.strip(): (v or "").strip() for k, v in raw.items() if k is not None}
            if any(cleaned.values()):
                rows.append(cleaned)
        return rows


def _write_csv_rows(path: Path, header: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        writer.writeheader()
        for r in rows:
            writer.writerow({k: r.get(k, "") for k in header})


def _parse_session_md() -> dict[str, object]:
    path = SUBMISSION / "session.md"
    info: dict[str, object] = {"team": None, "overlap": None, "private": [], "stretch": []}
    if not path.is_file():
        return info
    text = path.read_text(encoding="utf-8-sig")
    m_team = re.search(r"^- (?:Nhóm|Cá nhân):\s*(\S+)", text, re.MULTILINE)
    if m_team:
        info["team"] = m_team.group(1).strip()
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        parts = [p.strip() for p in line.strip("|").split("|")]
        if len(parts) != 2:
            continue
        role, clip = parts
        if role.startswith("Overlap"):
            info["overlap"] = clip
        elif role.startswith("Riêng"):
            info["private"].append(clip)  # type: ignore[union-attr]
        elif role.startswith("Stretch"):
            info["stretch"].append(clip)  # type: ignore[union-attr]
    return info


def _checklist_counts(path: Path) -> tuple[int, int, str]:
    if not path.is_file():
        return 0, 0, ""
    text = path.read_text(encoding="utf-8-sig")
    done = len(re.findall(r"^- \[x\] ", text, re.MULTILINE | re.IGNORECASE))
    todo = len(re.findall(r"^- \[ \] ", text, re.MULTILINE))
    note = ""
    idx = text.find("Ghi chú bàn giao")
    if idx != -1:
        note = " ".join(ln.strip() for ln in text[idx:].splitlines()[1:] if ln.strip())
    return done, done + todo, note


def cmd_status(_args: argparse.Namespace) -> int:
    print("=== TRẠNG THÁI NHÓM ANHTRAISAYHI (DAY 20 · L2) ===")
    session = _parse_session_md()
    if session["team"]:
        priv: list[str] = session["private"]  # type: ignore[assignment]
        print(f"Mã nhóm : {session['team']}")
        print(f"Overlap : {session['overlap']} (Cả Dũng & Hiếu gán độc lập)")
        print(f"Dũng    : Clip 1–3 = {', '.join(priv[:3]) or '—'}")
        print(f"Hiếu    : Clip 4–6 = {', '.join(priv[3:6]) or '—'}")
    else:
        print("Chưa có submission/session.md → Đợi Coach đọc mã phiên rồi Dũng chạy `svmlab.session assign`.")

    print("\n--- Tiến độ cá nhân ---")
    for who, label in [("dung", "Hà Huy Dũng (dung)"), ("hieu", "Triệu Hoàng Hiếu (hieu)")]:
        done, total, note = _checklist_counts(WORK / who / "status.md")
        print(f"- {label}: {done}/{total} mục xong")
        if note:
            print(f"  Bàn giao: {note}")

    print("\n--- File làm việc song song (work/) ---")
    ec_d = _read_csv_rows(WORK / "dung" / "edge_cases_dung.csv", EDGE_HEADER)
    ec_h = _read_csv_rows(WORK / "hieu" / "edge_cases_hieu.csv", EDGE_HEADER)
    qc_d = _read_csv_rows(WORK / "dung" / "qc2_dung.csv", QC2_HEADER)
    qc_h = _read_csv_rows(WORK / "hieu" / "qc2_hieu.csv", QC2_HEADER)
    print(f"- edge_cases : Dũng {len(ec_d)} dòng | Hiếu {len(ec_h)} dòng | Tổng {len(ec_d) + len(ec_h)} (mục tiêu ≥ 5)")
    print(f"- qc2_sheet  : Dũng {len(qc_d)} dòng (mục tiêu 27) | Hiếu {len(qc_h)} dòng (mục tiêu 36) | Tổng {len(qc_d) + len(qc_h)} (mục tiêu ≥ 60)")

    print("\n--- XML hiện có trong submission/ ---")
    for label, folder in [
        ("prelabel/ (cần 2 XML)", SUBMISSION / "prelabel"),
        ("cvat_export/v0/ (cần 2 XML overlap)", SUBMISSION / "cvat_export" / "v0"),
        ("cvat_export/v1/ (cần 2 overlap + 1 team-gold + 6 riêng = 9 XML)", SUBMISSION / "cvat_export" / "v1"),
    ]:
        xmls = sorted(p.name for p in folder.glob("*.xml")) if folder.is_dir() else []
        print(f"- {label}: {len(xmls)} file" + (f" ({', '.join(xmls)})" if xmls else ""))

    print("\n--- Tệp bắt buộc trong submission/ ---")
    missing = []
    for name in REQUIRED_SUBMISSION_FILES:
        p = SUBMISSION / name
        ok = p.is_file() and p.stat().st_size > 0
        mark = "[OK]" if ok else "[--]"
        if not ok:
            missing.append(name)
        print(f"  {mark} submission/{name}")
    cr_ok = any((SUBMISSION / n).is_file() and (SUBMISSION / n).stat().st_size > 0 for n in ("cr_form.csv", "cr_ids.txt"))
    print(f"  {'[OK]' if cr_ok else '[--]'} submission/cr_form.csv hoặc cr_ids.txt")
    if missing:
        print(f"\nCòn thiếu {len(missing)} tệp chưa tạo: {', '.join(missing)}")
    return 0


def cmd_merge(_args: argparse.Namespace) -> int:
    warnings: list[str] = []

    # 1. Merge edge_cases.csv
    ec_d = _read_csv_rows(WORK / "dung" / "edge_cases_dung.csv", EDGE_HEADER)
    ec_h = _read_csv_rows(WORK / "hieu" / "edge_cases_hieu.csv", EDGE_HEADER)
    ec_all = ec_d + ec_h
    existing_ec = _read_csv_rows(SUBMISSION / "edge_cases.csv", EDGE_HEADER)
    if ec_all or not existing_ec:
        seen_ec: set[str] = set()
        for row in ec_all:
            ec_id = row["ec_id"]
            if ec_id in seen_ec:
                warnings.append(f"edge_cases: trùng ec_id '{ec_id}'")
            seen_ec.add(ec_id)
            if row["rule_id"] and not RULE_ID_RE.match(row["rule_id"]):
                warnings.append(f"edge_cases ({ec_id}): rule_id '{row['rule_id']}' chưa đúng dạng R-<NHÓM>-<số>")
        ec_all.sort(key=lambda r: (r["ec_id"], r["clip"], r["frame"]))
        _write_csv_rows(SUBMISSION / "edge_cases.csv", EDGE_HEADER, ec_all)
        print(f"[MERGE] submission/edge_cases.csv: {len(ec_all)} ca (Dũng {len(ec_d)} + Hiếu {len(ec_h)})")
    else:
        print(f"[SKIP] submission/edge_cases.csv đang có {len(existing_ec)} dòng thủ công, chưa ghi đè vì work/* đang rỗng.")

    # 2. Merge qc2_sheet.csv
    qc_d = _read_csv_rows(WORK / "dung" / "qc2_dung.csv", QC2_HEADER)
    qc_h = _read_csv_rows(WORK / "hieu" / "qc2_hieu.csv", QC2_HEADER)
    qc_all = qc_d + qc_h
    existing_qc = _read_csv_rows(SUBMISSION / "qc2_sheet.csv", QC2_HEADER)
    if qc_all or not existing_qc:
        distinct_labels: set[tuple[str, str, str]] = set()
        for idx, row in enumerate(qc_all, 1):
            distinct_labels.add((row["clip"], row["frame"], row["track_id"]))
            has_err = bool(row["qc_code"] or row["severity"])
            if has_err and not (row["qc_code"] and row["severity"] and row["rule_id"]):
                warnings.append(f"qc2 dòng {idx} ({row['label_id']}): dòng có lỗi phải điền đủ qc_code, severity và rule_id")
            if row["rule_id"] and not RULE_ID_RE.match(row["rule_id"]):
                warnings.append(f"qc2 dòng {idx} ({row['label_id']}): rule_id '{row['rule_id']}' chưa đúng dạng R-<NHÓM>-<số>")
        qc_all.sort(key=lambda r: (r["clip"], r["label_id"], r["frame"]))
        _write_csv_rows(SUBMISSION / "qc2_sheet.csv", QC2_HEADER, qc_all)
        print(
            f"[MERGE] submission/qc2_sheet.csv: {len(qc_all)} dòng, "
            f"{len(distinct_labels)} nhãn riêng biệt (Dũng {len(qc_d)} + Hiếu {len(qc_h)}; mục tiêu ≥ 60)"
        )
    else:
        print(f"[SKIP] submission/qc2_sheet.csv đang có {len(existing_qc)} dòng thủ công, chưa ghi đè vì work/* đang rỗng.")

    # 3. Merge exit_ticket_retro.md
    exit_d = WORK / "dung" / "exit_dung.md"
    exit_h = WORK / "hieu" / "exit_hieu.md"
    if exit_d.is_file() and exit_h.is_file():
        d_text = exit_d.read_text(encoding="utf-8-sig").strip()
        h_text = exit_h.read_text(encoding="utf-8-sig").strip()
        merged_exit = (
            "# Exit ticket và retro · Day 20\n\n"
            "## Tự chấm (7 điểm)\n\n"
            f"{d_text}\n\n"
            f"{h_text}\n"
        )
        (SUBMISSION / "exit_ticket_retro.md").write_text(merged_exit, encoding="utf-8")
        print("[MERGE] submission/exit_ticket_retro.md: đã gộp phần của Dũng và Hiếu")

    if warnings:
        print("\n[CẢNH BÁO KIỂM TRA DỮ LIỆU]")
        for w in warnings:
            print(f"  - {w}")
    return 0


def _check_staged_safety() -> list[str]:
    res = _run(["git", "diff", "--cached", "--name-only"], capture=True)
    staged = [ln.strip() for ln in res.stdout.splitlines() if ln.strip()]
    errors: list[str] = []
    for rel in staged:
        p = ROOT / rel
        if rel.startswith("data/") and rel != "data/README.md":
            errors.append(f"Cấm commit tệp trong data/: {rel}")
        if p.suffix.lower() in FORBIDDEN_SUFFIXES:
            errors.append(f"Cấm commit định dạng {p.suffix}: {rel}")
        if p.is_file() and p.suffix.lower() in {".md", ".csv", ".txt", ".xml", ".py", ".json"}:
            try:
                content = p.read_text(encoding="utf-8-sig", errors="ignore")
                if SENSITIVE_RE.search(content):
                    errors.append(f"Phát hiện chuỗi giống MSSV trong {rel} (repo Public không được chứa MSSV)")
            except OSError:
                pass
    return errors


def _owned_paths(who: str, include_merged: bool, stage_all: bool) -> list[str]:
    if stage_all:
        return ["TEAM.md", "PLAN.md", "work", "submission", "scripts/team_sync.py"]
    paths = [f"work/{who}"]
    if who == "dung":
        paths.extend([
            "TEAM.md",
            "PLAN.md",
            "scripts/team_sync.py",
            "submission/session.md",
            "submission/guideline_v0.pdf",
            "submission/guideline_v1.pdf",
            "submission/changelog.md",
            "submission/cr_form.csv",
            "submission/cr_ids.txt",
            "submission/clip_metadata.csv",
            "submission/prelabel_report.md",
            "submission/iaa_report.md",
            "submission/gold_report.md",
            "submission/decision.md",
            "submission/present.pdf",
        ])
        for sub in ("v0", "v1"):
            folder = SUBMISSION / "cvat_export" / sub
            if folder.is_dir():
                for p in folder.glob("*_dung.xml"):
                    paths.append(p.relative_to(ROOT).as_posix())
    else:
        paths.extend(["TEAM.md"])
        prelabel_dir = SUBMISSION / "prelabel"
        if prelabel_dir.is_dir():
            for p in prelabel_dir.glob("*.xml"):
                paths.append(p.relative_to(ROOT).as_posix())
        for sub in ("v0", "v1"):
            folder = SUBMISSION / "cvat_export" / sub
            if folder.is_dir():
                for pat in ("*_hieu.xml", "*_team-gold.xml"):
                    for p in folder.glob(pat):
                        paths.append(p.relative_to(ROOT).as_posix())
    if include_merged:
        paths.extend([
            "submission/edge_cases.csv",
            "submission/qc2_sheet.csv",
            "submission/exit_ticket_retro.md",
        ])
    return [p for p in paths if (ROOT / p).exists()]


def cmd_sync(args: argparse.Namespace) -> int:
    print(f"[SYNC] Đang kéo thay đổi mới nhất từ origin/main cho `{args.who}`...")
    pull = _run(["git", "pull", "--rebase", "--autostash", "origin", "main"], check=False)
    if pull.returncode != 0:
        print("[LỖI] `git pull --rebase` thất bại. Xử lý conflict rồi chạy lại.", file=sys.stderr)
        return 1

    if args.merge:
        cmd_merge(args)

    targets = _owned_paths(args.who, include_merged=args.merge, stage_all=args.all)
    if not targets:
        print("[SYNC] Không có tệp nào thuộc phạm vi để stage.")
        return 0

    _run(["git", "add", "--", *targets])
    staged = _run(["git", "diff", "--cached", "--name-only"], capture=True).stdout.strip().splitlines()
    if not staged:
        print("[SYNC] Không có thay đổi mới nào để commit. Bạn đã đồng bộ với origin/main.")
        return 0

    errors = _check_staged_safety()
    if errors:
        _run(["git", "reset", "HEAD", "--", *staged], check=False)
        print("[BỊ CHẶN - AN TOÀN DỮ LIỆU]", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 2

    print("[SYNC] Các tệp sẽ commit:")
    for s in staged:
        print(f"  + {s}")

    if args.dry_run:
        _run(["git", "reset", "HEAD", "--", *staged], check=False)
        print("[DRY-RUN] Đã kiểm tra xong, chưa commit/push.")
        return 0

    msg = f"[{args.who}] {args.message}"
    _run(["git", "commit", "-m", msg])
    _run(["git", "push", "-u", "origin", "main"])
    print(f"[SYNC] Đã đồng bộ thành công lên origin/main ({msg}).")
    return 0


def cmd_run_reports(args: argparse.Namespace) -> int:
    session = _parse_session_md()
    team = args.team or session["team"]
    overlap = args.overlap or session["overlap"]
    if not team or not overlap:
        print("[LỖI] Thiếu --team hoặc --overlap (và chưa thấy trong submission/session.md).", file=sys.stderr)
        return 2

    py = sys.executable
    print("[1/4] Làm sạch metadata XML trong submission/...")
    _run([py, "-m", "svmlab.cvat_video", "scrub", "submission"])

    v0_dir = SUBMISSION / "cvat_export" / "v0"
    v1_dir = SUBMISSION / "cvat_export" / "v1"
    v0_d = v0_dir / f"{team}_{overlap}_dung.xml"
    v0_h = v0_dir / f"{team}_{overlap}_hieu.xml"
    v1_d = v1_dir / f"{team}_{overlap}_dung.xml"
    v1_h = v1_dir / f"{team}_{overlap}_hieu.xml"
    gold = v1_dir / f"{team}_{overlap}_team-gold.xml"

    print("\n[2/4] Kiểm tra track (check_tracks)...")
    check_targets = sorted((v0_dir if args.v0_only else v1_dir).glob("*.xml"))
    if not check_targets:
        print("  Chưa có file XML nào để check_tracks.")
    for xml in check_targets:
        print(f"  -> {xml.relative_to(ROOT)}")
        _run([py, "-m", "svmlab.check_tracks", str(xml)], check=False)

    print("\n[3/4] Đo đồng thuận (iaa_video)...")
    if not (v0_d.is_file() and v0_h.is_file()):
        print(f"  Chưa đủ 2 XML v0: {v0_d.name} và {v0_h.name}")
        return 0
    if args.v0_only:
        _run([py, "-m", "svmlab.iaa_video", str(v0_d), str(v0_h), "--out", str(WORK / "iaa_v0.md")])
        print("  Đã tạo work/iaa_v0.md")
        return 0

    if not (v1_d.is_file() and v1_h.is_file()):
        print(f"  Chưa đủ 2 XML v1 độc lập: {v1_d.name} và {v1_h.name}. Tạm tạo work/iaa_v0.md trước.")
        _run([py, "-m", "svmlab.iaa_video", str(v0_d), str(v0_h), "--out", str(WORK / "iaa_v0.md")])
        return 0

    _run([
        py, "-m", "svmlab.iaa_video",
        str(v0_d), str(v0_h),
        "--v1", str(v1_d), str(v1_h),
        "--out", str(SUBMISSION / "iaa_report.md"),
    ])

    print("\n[4/4] So team-gold & tính quyết định QC (gold_compare)...")
    if not gold.is_file():
        print(f"  Chưa có {gold.name}. Chờ Hiếu xuất team-gold rồi chạy lại.")
        return 0
    _run([
        py, "-m", "svmlab.gold_compare",
        "--gold", str(gold),
        str(v1_d), str(v1_h),
        "--qc", str(SUBMISSION / "qc2_sheet.csv"),
        "--qc-exports", str(v1_dir),
        "--team", str(team),
        "--session-report", str(SUBMISSION / "session.md"),
        "--out", str(SUBMISSION / "gold_report.md"),
    ])
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    session = _parse_session_md()
    team = args.team or session["team"]
    if not team:
        print("[LỖI] Thiếu --team (và chưa thấy trong submission/session.md).", file=sys.stderr)
        return 2
    cmd = [
        sys.executable, "-m", "svmlab.session", "verify",
        "--team", str(team),
        "--code", args.code,
        "--pool", args.pool,
        "--submission", "submission",
    ]
    if args.exit_ticket_in_form:
        cmd.append("--exit-ticket-in-form")
    if args.after:
        cmd.extend(["--after", args.after])
    res = _run(cmd, check=False)
    return res.returncode


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Điều phối song song & đồng bộ Git cho nhóm ANHTRAISAYHI (Day 20).")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("status", help="Xem tiến độ chung của Dũng & Hiếu và checklist submission/")
    sub.add_parser("merge", help="Gộp edge_cases, qc2_sheet, exit_ticket từ work/dung và work/hieu sang submission/")

    p_sync = sub.add_parser("sync", help="Pull --rebase, (tùy chọn merge), kiểm an toàn, commit & push")
    p_sync.add_argument("--who", required=True, choices=["dung", "hieu"], help="Người đang đồng bộ")
    p_sync.add_argument("-m", "--message", required=True, help="Mô tả ngắn công việc vừa làm")
    p_sync.add_argument("--merge", action="store_true", help="Chạy merge CSV/exit ticket trước khi commit")
    p_sync.add_argument("--all", action="store_true", help="Stage toàn bộ thay đổi an toàn trong repo")
    p_sync.add_argument("--dry-run", action="store_true", help="Chỉ kiểm tra tệp sẽ commit, không commit/push")

    p_rep = sub.add_parser("run-reports", help="Chạy scrub, check_tracks, iaa_video, gold_compare từ XML thật")
    p_rep.add_argument("--team", help="Mã nhóm (mặc định đọc từ submission/session.md)")
    p_rep.add_argument("--overlap", help="Mã overlap clip (mặc định đọc từ submission/session.md)")
    p_rep.add_argument("--v0-only", action="store_true", help="Chỉ chạy check_tracks v0 và iaa_v0 (dùng ở Task 4)")

    p_ver = sub.add_parser("verify", help="Chạy svmlab.session verify --submission")
    p_ver.add_argument("--code", required=True, help="Mã phiên Coach công bố đầu buổi")
    p_ver.add_argument("--team", help="Mã nhóm (mặc định đọc từ submission/session.md)")
    p_ver.add_argument("--pool", default="data/pool.txt", help="Đường dẫn pool.txt (mặc định: data/pool.txt)")
    p_ver.add_argument("--exit-ticket-in-form", action="store_true", help="Nếu Coach thu exit ticket qua form")
    p_ver.add_argument("--after", help="Giờ bắt đầu buổi, vd. '2026-12-05 14:00'")

    args = ap.parse_args(argv)
    if args.cmd == "status":
        return cmd_status(args)
    if args.cmd == "merge":
        return cmd_merge(args)
    if args.cmd == "sync":
        return cmd_sync(args)
    if args.cmd == "run-reports":
        return cmd_run_reports(args)
    if args.cmd == "verify":
        return cmd_verify(args)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
