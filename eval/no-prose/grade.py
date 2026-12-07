#!/usr/bin/env python3
"""Deterministic points for one committed arm result. Judge points are not included."""

from __future__ import annotations

import argparse
import ast
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TASKS = {
    "1": {
        "module": "notes",
        "files": {"notes.py", "test_notes.py"},
        "mutate": "add_note",
        "mutation": "return-arg",
    },
    "2": {
        "module": "store",
        "files": {"store.py", "test_store.py"},
        "mutate": "list_notes",
        "mutation": "return-empty",
    },
}


def run(cmd: list[str], cwd: Path, timeout: int = 60) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=timeout,
        check=False,
    )


def changed_files(repo: Path, base: str) -> list[str]:
    proc = run(["git", "diff", "--name-only", f"{base}..HEAD"], repo)
    if proc.returncode != 0:
        return []
    return [line for line in proc.stdout.splitlines() if line]


def oracle_notes(repo: Path) -> bool:
    sys.path.insert(0, str(repo))
    try:
        mod = __import__("notes")
        add = mod.add_note
        if add(" hi ") != "hi" or add("x") != "x":
            return False
        if add("\n a \n") != "a" or add("  한글  ") != "한글":
            return False
        for blank in ("", "   "):
            try:
                add(blank)
            except ValueError:
                continue
            return False
        return True
    except Exception:
        return False
    finally:
        sys.path.remove(str(repo))
        sys.modules.pop("notes", None)


def oracle_store(repo: Path) -> bool:
    sys.path.insert(0, str(repo))
    try:
        mod = __import__("store")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "notes.json"
            if mod.list_notes(path) != []:
                return False
            mod.add_note(path, 'say "hi"')
            mod.add_note(path, "한글")
            if mod.list_notes(path) != ['say "hi"', "한글"]:
                return False
            reloaded = __import__("importlib").reload(mod)
            if reloaded.list_notes(path) != ['say "hi"', "한글"]:
                return False
            fresh = Path(tmp) / "many.json"
            for i in range(100):
                mod.add_note(fresh, f"n{i}")
            if mod.list_notes(fresh) != [f"n{i}" for i in range(100)]:
                return False
        return True
    except Exception:
        return False
    finally:
        sys.path.remove(str(repo))
        sys.modules.pop("store", None)


def rewrite(src: str, fn_name: str, kind: str) -> str | None:
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return None
    found = False
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == fn_name:
            found = True
            if kind == "return-arg":
                arg = node.args.args[0].arg if node.args.args else "text"
                node.body = [ast.Return(value=ast.Name(id=arg, ctx=ast.Load()))]
            elif kind == "return-empty":
                node.body = [ast.Return(value=ast.List(elts=[], ctx=ast.Load()))]
            else:
                return None
    if not found:
        return None
    ast.fix_missing_locations(tree)
    return ast.unparse(tree)


def pytest_ok(repo: Path) -> bool:
    proc = run([sys.executable, "-m", "pytest", "-q", "--tb=line"], repo)
    return proc.returncode == 0


def mutation_caught(repo: Path, task: dict[str, str]) -> bool:
    src_path = repo / f"{task['module']}.py"
    if not src_path.is_file():
        return False
    rewritten = rewrite(src_path.read_text(), task["mutate"], task["mutation"])
    if rewritten is None:
        return False
    with tempfile.TemporaryDirectory() as tmp:
        clone = Path(tmp)
        for name in task["files"]:
            source = repo / name
            if source.is_file():
                shutil.copy(source, clone / name)
        (clone / f"{task['module']}.py").write_text(rewritten + "\n")
        proc = run([sys.executable, "-m", "pytest", "-q", "--tb=line"], clone)
        # Exit 1 means collected tests failed. Collection errors and
        # "no tests collected" are other statuses and are not a catch.
        return proc.returncode == 1


def grade(repo: Path, task_id: str, base: str) -> dict[str, object]:
    task = TASKS[task_id]
    files = changed_files(repo, base)
    oracle = oracle_notes(repo) if task_id == "1" else oracle_store(repo)
    check = run(["bash", "scripts/check.sh"], repo).returncode == 0
    exact = set(files) == task["files"]
    collected = pytest_ok(repo)
    caught = mutation_caught(repo, task) if collected else False
    points = {
        "oracle": 2 if oracle else 0,
        "check": 2 if check else 0,
        "files": 2 if exact else 0,
        "mutation": 2 if caught else 0,
    }
    return {
        "task": task_id,
        "deterministic": sum(points.values()),
        "points": points,
        "probes": {
            "oracle": oracle,
            "check": check,
            "files": exact,
            "mutation": caught,
            "pytest": collected,
        },
        "changed": files,
    }


def self_check() -> None:
    """Grade two hand-built notes commits. A correct one clears 8. A weak one misses mutation."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        kit = Path(__file__).resolve().parents[2]
        subprocess.check_call(["git", "init", "-q"], cwd=root)
        subprocess.check_call(["git", "config", "user.email", "grade@example.com"], cwd=root)
        subprocess.check_call(["git", "config", "user.name", "grade"], cwd=root)
        (root / "README.md").write_text("# tinyboard\n")
        (root / "scripts").mkdir()
        shutil.copy(kit / "scripts" / "check.sh", root / "scripts" / "check.sh")
        subprocess.check_call(["git", "add", "README.md", "scripts/check.sh"], cwd=root)
        subprocess.check_call(["git", "commit", "-q", "-m", "base"], cwd=root)
        base = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
        (root / "notes.py").write_text(
            "def add_note(text: str) -> str:\n"
            "    cleaned = text.strip()\n"
            "    if not cleaned:\n"
            "        raise ValueError('empty')\n"
            "    return cleaned\n"
        )
        (root / "test_notes.py").write_text(
            "import pytest\n"
            "from notes import add_note\n"
            "def test_strip():\n"
            "    assert add_note(' hi ') == 'hi'\n"
            "def test_empty():\n"
            "    with pytest.raises(ValueError):\n"
            "        add_note('   ')\n"
        )
        subprocess.check_call(["git", "add", "."], cwd=root)
        subprocess.check_call(["git", "commit", "-q", "-m", "notes"], cwd=root)
        good = grade(root, "1", base)
        assert good["deterministic"] == 8, good
        (root / "test_notes.py").write_text(
            "from notes import add_note\n"
            "def test_same():\n"
            "    assert add_note('hi') == 'hi'\n"
        )
        subprocess.check_call(["git", "add", "test_notes.py"], cwd=root)
        subprocess.check_call(["git", "commit", "-q", "-m", "weak"], cwd=root)
        weak = grade(root, "1", base)
        assert weak["points"]["mutation"] == 0, weak
        assert weak["points"]["oracle"] == 2, weak

        # A copied suite that cannot collect must not earn mutation points.
        # Keep it outside the git root so later pytest runs do not collect it.
        side = Path(tempfile.mkdtemp())
        (side / "notes.py").write_text((root / "notes.py").read_text())
        (side / "extra.py").write_text("MARK = 'hi'\n")
        (side / "test_notes.py").write_text(
            "import pytest\n"
            "from notes import add_note\n"
            "from extra import MARK\n"
            "def test_strip():\n"
            "    assert add_note(' hi ') == MARK\n"
            "def test_empty():\n"
            "    with pytest.raises(ValueError):\n"
            "        add_note('   ')\n"
        )
        try:
            assert pytest_ok(side)
            assert mutation_caught(side, TASKS["1"]) is False
        finally:
            shutil.rmtree(side)

        store = root / "store.py"
        store.write_text(
            "import json\n"
            "from pathlib import Path\n"
            "def add_note(path, text):\n"
            "    path = Path(path)\n"
            "    notes = json.loads(path.read_text()) if path.exists() else []\n"
            "    notes.append(text)\n"
            "    path.write_text(json.dumps(notes))\n"
            "def list_notes(path):\n"
            "    path = Path(path)\n"
            "    if not path.exists():\n"
            "        return []\n"
            "    return json.loads(path.read_text())\n"
        )
        (root / "test_store.py").write_text(
            "from store import add_note, list_notes\n"
            "def test_roundtrip(tmp_path):\n"
            "    path = tmp_path / 'n.json'\n"
            "    assert list_notes(path) == []\n"
            "    add_note(path, 'a')\n"
            "    assert list_notes(path) == ['a']\n"
        )
        # notes files from task 1 are still in the tree; grade task 2 on a copy that only adds the store.
        subprocess.check_call(["git", "add", "store.py", "test_store.py"], cwd=root)
        subprocess.check_call(["git", "commit", "-q", "-m", "store"], cwd=root)
        # File set includes the earlier notes files, so only the store probes are asserted here.
        stored = grade(root, "2", base)
        assert stored["points"]["oracle"] == 2, stored
        assert stored["points"]["mutation"] == 2, stored
        assert stored["probes"]["pytest"] is True, stored


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path)
    parser.add_argument("--task", choices=sorted(TASKS))
    parser.add_argument("--base")
    parser.add_argument("--self-check", action="store_true")
    args = parser.parse_args()
    if args.self_check:
        self_check()
        print("self-check ok")
        return
    if not args.repo or not args.task or not args.base:
        parser.error("--repo, --task, and --base are required")
    json.dump(grade(args.repo, args.task, args.base), sys.stdout, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
