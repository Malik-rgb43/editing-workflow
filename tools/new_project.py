"""new_project - scaffold ``<work_root>/projects/<slug>/{source,hf,final,_work}`` under an ASCII work root.

* The folder name is an ASCII slug of the (Hebrew) title; the display title lives in ``project.json`` (never in a folder name).
* Source files are COPIED (never moved or renamed) into ``source/`` and verified (size + SHA-256). A failed verification is
  reported and the tool exits non-zero (the original script once stopped on ``rmdir ... busy`` without copying).
* ``hf/`` receives the BRIEF.md and DESIGN.md templates from ``agent-content/techniques/templates/`` (never overwritten if present).
  No pre-filled PROMPT.md: the editor writes the decisions for THIS video (pro-video-editor, Step 3).
* ``--init-hyperframes`` runs the PINNED engine's ``init . --non-interactive`` in the still-empty ``hf/`` BEFORE the templates are written
  (``init`` refuses a folder that already has files; found by a live run). It never downloads the engine, never runs ``npx hyperframes@latest``,
  and refuses when the engine or the project sits under a non-ASCII path (``init`` then silently skips index.html).
* The work root comes from --work-root, ``AVC_PATHS_WORK_ROOT`` or ``[paths] work_root`` in toolkit.toml. With none set the tool
  refuses and proposes an ASCII folder instead of guessing one.

Usage:
    python tools/new_project.py "<title>" [--work-root DIR] [--copy FILE_OR_DIR ...] [--slug name] [--init-hyperframes] [--json]
Exit: 0 created and verified, 2 refused / verification failed, 3 tool error.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

import _common  # noqa: F401


def default_proposal() -> str:
    return "C:\\avc-work" if os.name == "nt" else str(Path.home() / "avc-work")


def _init_hyperframes(hf: Path) -> dict:
    """Run ``hyperframes init . --non-interactive`` with the pinned engine in an EMPTY ``hf/``; report, never raise."""
    from core import hf_engine
    from core.procs import run

    ours = {"assets", "fonts", "BRIEF.md", "DESIGN.md", "gsap.min.js"}  # what new_project itself puts there: not a reason to refuse init
    if (hf / "index.html").exists():
        return {"ok": True, "exit": None, "index_html_created": True, "why": "hf/index.html already exists (kept as it is)"}
    if any(x.name not in ours for x in hf.iterdir()):
        return {"ok": False, "exit": None, "index_html_created": False, "why": "hf/ holds other files and no index.html: move them out (or into source/) and run again"}
    if not hf_engine.is_ascii_path(hf):
        return {"ok": False, "exit": None, "index_html_created": False, "why": f"{hf} is not an ASCII path: init would silently skip index.html"}
    eng = hf_engine.find()
    if eng is None:
        return {"ok": False, "exit": None, "index_html_created": False, "why": "HyperFrames engine not found (run `python install/bootstrap.py apply`, or install Node.js LTS)"}
    prob = hf_engine.non_ascii_problem(eng)
    if prob:
        return {"ok": False, "exit": None, "index_html_created": False, "why": prob}
    tmp = hf.parent / "_work" / "_hf_init"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    r = run(list(eng.argv) + ["init", ".", "--non-interactive"], cwd=tmp, env=hf_engine.run_env(), timeout=300)  # init wants an empty folder
    for item in tmp.iterdir():
        if not (hf / item.name).exists():
            shutil.move(str(item), str(hf / item.name))
    shutil.rmtree(tmp, ignore_errors=True)
    made = (hf / "index.html").exists()
    return {"ok": r.returncode == 0 and made, "exit": r.returncode, "index_html_created": made}


TEMPLATES = Path(__file__).resolve().parents[1] / "agent-content" / "techniques" / "templates"
GSAP_LOCAL = Path(__file__).resolve().parents[1] / "node_modules" / "gsap" / "dist" / "gsap.min.js"  # pinned in package.json (3.14.2)
CDN_GSAP = re.compile(r'<script\s+src="https://cdn\.jsdelivr\.net/npm/gsap@[^"]*/dist/gsap\.min\.js"\s*>\s*</script>')


def vendor_gsap(hf: Path) -> dict:
    """Copy the pinned GSAP into hf/assets/ and point index.html at it: compositions never load a CDN (hf_preflight refuses network URLs)."""
    out = {"copied": False, "rewired": False}
    dst = hf / "assets" / "gsap.min.js"
    if GSAP_LOCAL.is_file() and not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(GSAP_LOCAL, dst)
        out["copied"] = True
    elif not GSAP_LOCAL.is_file() and not dst.exists():
        out["why"] = "node_modules/gsap is missing: run `npm ci --ignore-scripts` in the toolkit folder (bootstrap.py apply does it)"
    idx = hf / "index.html"
    if idx.is_file():
        html = idx.read_text(encoding="utf-8")
        new = CDN_GSAP.sub('<script src="assets/gsap.min.js"></script>', html)
        if new != html:
            idx.write_text(new, encoding="utf-8")
            out["rewired"] = True
    return out


def main(argv=None) -> int:
    if argv is None:
        argv = sys.argv[1:]
    ap = argparse.ArgumentParser(prog="new_project", description=__doc__.split("\n\n")[0])
    ap.add_argument("title")
    ap.add_argument("--work-root")
    ap.add_argument("--slug")
    ap.add_argument("--copy", nargs="*", default=[], help="source files/folders to COPY into source/")
    ap.add_argument("--init-hyperframes", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    from core.config import load_config
    from core.envelope import sha256_file
    from core.errors import ToolkitError
    from core.fsio import fs_path
    from core.paths import project_paths

    try:
        cfg = load_config()
        cfg_root = cfg.path("paths.work_root")
        wr = args.work_root or os.environ.get("AVC_PATHS_WORK_ROOT") or (str(cfg_root) if cfg_root else "")
        if not wr:
            print(f"new_project: no work root configured. Choose an ASCII folder (e.g. {default_proposal()}) and pass --work-root or set AVC_PATHS_WORK_ROOT.", file=sys.stderr)
            return 2
        pp = project_paths(wr, args.title, slug=args.slug, folders=cfg.output_names())
        if (pp.root / "project.json").exists():
            existing = pp.title_from_disk()
            if existing != args.title:
                print(f"new_project: the folder {pp.root} already holds the project {existing!r} (slug {pp.slug!r}).\n"
                      f"  To CONTINUE that project: run again with its exact title:  new_project.py \"{existing}\" --slug {pp.slug}\n"
                      f"  To start a NEW project: pass another slug, e.g.  --slug {pp.slug}-2", file=sys.stderr)
                return 2
            reused = True
        else:
            reused = False
        pp.ensure()
        init = None
        if args.init_hyperframes:
            init = _init_hyperframes(pp.hf)
        (pp.hf / "assets").mkdir(parents=True, exist_ok=True)
        gsap = vendor_gsap(pp.hf)
        files = {name: TEMPLATES / name for name in ("BRIEF.md", "DESIGN.md")}
        written = []
        for name, src_tpl in files.items():
            dst = pp.hf / name
            if src_tpl.is_file() and not dst.exists():
                shutil.copyfile(src_tpl, dst)
                written.append(name)
        (pp.hf / "fonts").mkdir(exist_ok=True)
        (pp.hf / "assets").mkdir(exist_ok=True)
        copied, failed = [], []
        for item in args.copy:
            src = Path(item)
            if not src.exists():
                failed.append({"file": item, "why": "not found"})
                continue
            files = [src] if src.is_file() else [p for p in src.rglob("*") if p.is_file()]
            for f in files:
                rel = Path(f.name) if src.is_file() else f.relative_to(src)
                dst = pp.source / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                if dst.exists():
                    if dst.stat().st_size == f.stat().st_size and sha256_file(dst) == sha256_file(f):
                        copied.append({"file": str(f), "to": str(dst), "already": True})  # re-run on the same project: nothing to do
                    else:
                        failed.append({"file": str(f), "why": "a DIFFERENT file with this name is already in source/ (never overwritten): rename one of them"})
                    continue
                shutil.copy2(fs_path(f), fs_path(dst))
                if dst.stat().st_size == f.stat().st_size and sha256_file(dst) == sha256_file(f):
                    copied.append({"file": str(f), "to": str(dst)})
                else:
                    failed.append({"file": str(f), "why": "verification failed (size/hash differ)"})
        report = {"slug": pp.slug, "title": args.title, "root": str(pp.root), "source": str(pp.source), "hf": str(pp.hf), "final": str(pp.final), "work": str(pp.work), "copied": copied, "failed": failed, "hyperframes_init": init,
                  "templates_written": written, "reused": reused, "gsap": gsap}
        if args.json:
            print(json.dumps(report, ensure_ascii=False, indent=2))
        else:
            print(f"{'reused (existing project)' if reused else 'created'} {pp.root}\n  copied {len(copied)} file(s), {len(failed)} failed" + (f"\n  hyperframes init: {init}" if init else ""))
        return 2 if failed or (init is not None and not init.get("ok")) else 0
    except ToolkitError as exc:
        print(f"new_project: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
