"""Công cụ điều phối làm việc song song & đồng bộ liên tục cho nhóm ANHTRAISAYHI — N99 (Day 20 · L2 · 4 thành viên).

Chỉ dùng thư viện chuẩn Python 3.10+. Không thay thế hay bịa số liệu của `svmlab/`.
Hỗ trợ 4 thành viên làm song song 0% merge conflict:
  - `dung` (@hdung25)          : Guideline Owner + Data/Repo Lead + Annotator 1 (`clip_086`, `clip_011`, `clip_052`)
  - `hieu` (@hieuwewe123)      : Pre-label Lead + Annotator 2 (`clip_086`, `clip_226`, `clip_357`)
  - `huy`  (@MHuy21)           : Edge-case & CR Drafting Lead + Annotator 3 (`clip_086`, `clip_164`, `clip_224`)
  - `quan` (@phamminhquan1101) : Dedicated Reviewer / QA Lead + Phân xử `team-gold` (`clip_086`)

Lệnh chính:
  - `status`      : Xem tiến độ cả 4 người, bảng phân clip, đếm dòng CSV & XML trong `submission/`
  - `merge`       : Gộp `edge_cases`, `qc2_sheet`, `exit_ticket_retro` từ `work/{dung,hieu,huy,quan}/` sang `submission/`
  - `sync`        : Tự `git pull --rebase --autostash`, (tùy chọn `--merge`), chặn file cấm/MSSV, commit & push
  - `run-reports` : Tự nhận diện đủ 2–3 annotator độc lập trên overlap clip để chạy `scrub`, `check_tracks`, `iaa_video`, `gold_compare`
  - `verify`      : Chạy `svmlab.session verify --submission`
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

MEMBERS: list[tuple[str, str, int]] = [
    ("dung", "Hà Huy Dũng (@hdung25)", 10),
    ("hieu", "Triệu Hoàng Hiếu (@hieuwewe123)", 10),
    ("huy", "Dương Mạnh Huy (@MHuy21)", 10),
    ("quan", "Phạm Minh Quân (@phamminhquan1101)", 40),
]
MEMBER_KEYS = [m[0] for m in MEMBERS]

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
    print("=== TRẠNG THÁI NHÓM ANHTRAISAYHI · N99 (DAY 20 · L2 · 4 THÀNH VIÊN) ===")
    session = _parse_session_md()
    if session["team"]:
        priv: list[str] = session["private"]  # type: ignore[assignment]
        print(f"Mã nhóm : {session['team']}")
        print(f"Overlap : {session['overlap']} (3 annotator độc lập: dung, hieu, huy | team-gold: quan)")
        if len(priv) >= 6:
            print(f"Dũng    : {priv[0]}, {priv[1]} (kiểm chéo: {priv[4]})")
            print(f"Huy     : {priv[2]}, {priv[3]} (kiểm chéo: {priv[5]})")
            print(f"Hiếu    : {priv[4]}, {priv[5]} (Pre-label: {priv[5]} | kiểm chéo: {priv[3]})")
            print(f"Quân    : team-gold ({session['overlap']}) + QA chính ({session['overlap']}, {priv[0]}, {priv[1]}, {priv[2]})")
    else:
        print("Chưa có submission/session.md → Dũng chạy `svmlab.session assign`.")

    print("\n--- Tiến độ 4 thành viên ---")
    for who, label, _qc_target in MEMBERS:
        done, total, note = _checklist_counts(WORK / who / "status.md")
        print(f"- {label}: {done}/{total} mục xong")
        if note:
            print(f"  Bàn giao: {note}")

    print("\n--- File làm việc song song (work/) ---")
    ec_parts = []
    qc_parts = []
    ec_total = 0
    qc_total = 0
    for who, _label, qc_target in MEMBERS:
        ec_n = len(_read_csv_rows(WORK / who / f"edge_cases_{who}.csv", EDGE_HEADER))
        qc_n = len(_read_csv_rows(WORK / who / f"qc2_{who}.csv", QC2_HEADER))
        ec_total += ec_n
        qc_total += qc_n
        ec_parts.append(f"{who}:{ec_n}")
        qc_parts.append(f"{who}:{qc_n}/{qc_target}")
    print(f"- edge_cases : {' | '.join(ec_parts)} => Tổng {ec_total} (tối thiểu 5, mục tiêu 8–10)")
    print(f"- qc2_sheet  : {' | '.join(qc_parts)} => Tổng {qc_total} (tối thiểu 60, mục tiêu 70)")

    print("\n--- XML hiện có trong submission/ ---")
    for label, folder in [
        ("prelabel/ (cần 2 XML)", SUBMISSION / "prelabel"),
        ("cvat_export/v0/ (cần 3 XML overlap: dung, hieu, huy)", SUBMISSION / "cvat_export" / "v0"),
        ("cvat_export/v1/ (cần 3 overlap + 1 team-gold + 6 riêng = 10 XML)", SUBMISSION / "cvat_export" / "v1"),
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

    # 1. Merge edge_cases.csv from all 4 members
    ec_all: list[dict[str, str]] = []
    ec_counts: list[str] = []
    for who in MEMBER_KEYS:
        rows = _read_csv_rows(WORK / who / f"edge_cases_{who}.csv", EDGE_HEADER)
        ec_all.extend(rows)
        ec_counts.append(f"{who}:{len(rows)}")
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
        print(f"[MERGE] submission/edge_cases.csv: {len(ec_all)} ca ({', '.join(ec_counts)})")
    else:
        print(f"[SKIP] submission/edge_cases.csv đang có {len(existing_ec)} dòng thủ công, chưa ghi đè vì work/* đang rỗng.")

    # 2. Merge qc2_sheet.csv from all 4 members
    qc_all: list[dict[str, str]] = []
    qc_counts: list[str] = []
    for who in MEMBER_KEYS:
        rows = _read_csv_rows(WORK / who / f"qc2_{who}.csv", QC2_HEADER)
        qc_all.extend(rows)
        qc_counts.append(f"{who}:{len(rows)}")
    existing_qc = _read_csv_rows(SUBMISSION / "qc2_sheet.csv", QC2_HEADER)
    if qc_all or not existing_qc:
        distinct_labels: set[tuple[str, str, str]] = set()
        per_clip: dict[str, set[tuple[str, str, str]]] = {}
        for idx, row in enumerate(qc_all, 1):
            key = (row["clip"], row["frame"], row["track_id"])
            distinct_labels.add(key)
            per_clip.setdefault(row["clip"], set()).add(key)
            has_err = bool(row["qc_code"] or row["severity"])
            if has_err and not (row["qc_code"] and row["severity"] and row["rule_id"]):
                warnings.append(f"qc2 dòng {idx} ({row['label_id']}): dòng có lỗi phải điền đủ qc_code, severity và rule_id")
            if row["rule_id"] and not RULE_ID_RE.match(row["rule_id"]):
                warnings.append(f"qc2 dòng {idx} ({row['label_id']}): rule_id '{row['rule_id']}' chưa đúng dạng R-<NHÓM>-<số>")
        qc_all.sort(key=lambda r: (r["clip"], r["label_id"], r["frame"]))
        _write_csv_rows(SUBMISSION / "qc2_sheet.csv", QC2_HEADER, qc_all)
        clip_summary = ", ".join(f"{c}:{len(s)}" for c, s in sorted(per_clip.items())) if per_clip else "chưa có"
        print(
            f"[MERGE] submission/qc2_sheet.csv: {len(qc_all)} dòng, "
            f"{len(distinct_labels)} nhãn riêng biệt ({', '.join(qc_counts)}; theo clip: {clip_summary})"
        )
    else:
        print(f"[SKIP] submission/qc2_sheet.csv đang có {len(existing_qc)} dòng thủ công, chưa ghi đè vì work/* đang rỗng.")

    # 3. Merge exit_ticket_retro.md from all 4 members
    sections = []
    for who in MEMBER_KEYS:
        p = WORK / who / f"exit_{who}.md"
        if p.is_file():
            sections.append(p.read_text(encoding="utf-8-sig").strip())
    if sections:
        merged_exit = (
            "# Exit ticket và retro · Day 20\n\n"
            "## Tự chấm (7 điểm)\n\n"
            + "\n\n".join(sections)
            + "\n"
        )
        (SUBMISSION / "exit_ticket_retro.md").write_text(merged_exit, encoding="utf-8")
        print(f"[MERGE] submission/exit_ticket_retro.md: đã gộp phần của {len(sections)} thành viên")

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
    elif who == "hieu":
        prelabel_dir = SUBMISSION / "prelabel"
        if prelabel_dir.is_dir():
            for p in prelabel_dir.glob("*.xml"):
                paths.append(p.relative_to(ROOT).as_posix())
    elif who == "huy":
        paths.append("submission/cr_form.csv")
    elif who == "quan":
        paths.append("submission/clip_metadata.csv")
        v1_dir = SUBMISSION / "cvat_export" / "v1"
        if v1_dir.is_dir():
            for p in v1_dir.glob("*_team-gold.xml"):
                paths.append(p.relative_to(ROOT).as_posix())

    for sub in ("v0", "v1"):
        folder = SUBMISSION / "cvat_export" / sub
        if folder.is_dir():
            for p in folder.glob(f"*_{who}.xml"):
                paths.append(p.relative_to(ROOT).as_posix())

    if include_merged:
        paths.extend([
            "submission/edge_cases.csv",
            "submission/qc2_sheet.csv",
            "submission/exit_ticket_retro.md",
        ])
    return sorted({p for p in paths if (ROOT / p).exists()})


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


def _overlap_annotator_xmls(folder: Path, team: str, overlap: str) -> list[Path]:
    prefix = f"{team}_{overlap}_".casefold()
    found = []
    if folder.is_dir():
        for p in sorted(folder.glob("*.xml")):
            stem = p.stem.casefold()
            if stem.startswith(prefix) and not stem.endswith("_team-gold"):
                found.append(p)
    return found


def cmd_run_reports(args: argparse.Namespace) -> int:
    session = _parse_session_md()
    team = str(args.team or session["team"] or "")
    overlap = str(args.overlap or session["overlap"] or "")
    if not team or not overlap:
        print("[LỖI] Thiếu --team hoặc --overlap (và chưa thấy trong submission/session.md).", file=sys.stderr)
        return 2

    py = sys.executable
    print("[1/4] Làm sạch metadata XML trong submission/...")
    _run([py, "-m", "svmlab.cvat_video", "scrub", "submission"])

    v0_dir = SUBMISSION / "cvat_export" / "v0"
    v1_dir = SUBMISSION / "cvat_export" / "v1"
    v0_xmls = _overlap_annotator_xmls(v0_dir, team, overlap)
    v1_xmls = _overlap_annotator_xmls(v1_dir, team, overlap)
    gold = v1_dir / f"{team}_{overlap}_team-gold.xml"

    print("\n[2/4] Kiểm tra track (check_tracks)...")
    check_targets = sorted((v0_dir if args.v0_only else v1_dir).glob("*.xml"))
    if not check_targets:
        print("  Chưa có file XML nào để check_tracks.")
    for xml in check_targets:
        print(f"  -> {xml.relative_to(ROOT)}")
        _run([py, "-m", "svmlab.check_tracks", str(xml)], check=False)

    print(f"\n[3/4] Đo đồng thuận (iaa_video) — v0: {[p.name for p in v0_xmls]} | v1: {[p.name for p in v1_xmls]}...")
    if len(v0_xmls) < 2:
        print(f"  Cần ít nhất 2 XML độc lập trong v0/ cho {team}_{overlap}_*.xml (hiện có {len(v0_xmls)}).")
        return 0
    if args.v0_only:
        _run([py, "-m", "svmlab.iaa_video", *map(str, v0_xmls), "--out", str(WORK / "iaa_v0.md")])
        print("  Đã tạo work/iaa_v0.md")
        return 0

    if len(v1_xmls) < 2:
        print(f"  Chưa đủ ≥ 2 XML độc lập trong v1/ (hiện có {len(v1_xmls)}). Tạm tạo work/iaa_v0.md trước.")
        _run([py, "-m", "svmlab.iaa_video", *map(str, v0_xmls), "--out", str(WORK / "iaa_v0.md")])
        return 0

    _run([
        py, "-m", "svmlab.iaa_video",
        *map(str, v0_xmls),
        "--v1", *map(str, v1_xmls),
        "--out", str(SUBMISSION / "iaa_report.md"),
    ])

    print("\n[4/4] So team-gold & tính quyết định QC (gold_compare)...")
    if not gold.is_file():
        print(f"  Chưa có {gold.name}. Chờ Quân xuất team-gold rồi chạy lại.")
        return 0
    _run([
        py, "-m", "svmlab.gold_compare",
        "--gold", str(gold),
        *map(str, v1_xmls),
        "--qc", str(SUBMISSION / "qc2_sheet.csv"),
        "--qc-exports", str(v1_dir),
        "--team", team,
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
    ap = argparse.ArgumentParser(description="Điều phối song song & đồng bộ Git cho nhóm N99 (4 thành viên).")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("status", help="Xem tiến độ 4 thành viên và checklist submission/")
    sub.add_parser("merge", help="Gộp edge_cases, qc2_sheet, exit_ticket từ work/{dung,hieu,huy,quan} sang submission/")

    p_sync = sub.add_parser("sync", help="Pull --rebase, (tùy chọn merge), kiểm an toàn, commit & push")
    p_sync.add_argument("--who", required=True, choices=MEMBER_KEYS, help="Thành viên đang đồng bộ")
    p_sync.add_argument("-m", "--message", required=True, help="Mô tả ngắn công việc vừa làm")
    p_sync.add_argument("--merge", action="store_true", help="Chạy merge CSV/exit ticket trước khi commit")
    p_sync.add_argument("--all", action="store_true", help="Stage toàn bộ thay đổi an toàn trong repo")
    p_sync.add_argument("--dry-run", action="store_true", help="Chỉ kiểm tra tệp sẽ commit, không commit/push")

    p_rep = sub.add_parser("run-reports", help="Chạy scrub, check_tracks, iaa_video (2–3 annotator), gold_compare")
    p_rep.add_argument("--team", help="Mã nhóm (mặc định đọc từ submission/session.md)")
    p_rep.add_argument("--overlap", help="Mã overlap clip (mặc định đọc từ submission/session.md)")
    p_rep.add_argument("--v0-only", action="store_true", help="Chỉ chạy check_tracks v0 và iaa_v0 (Task 4)")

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
