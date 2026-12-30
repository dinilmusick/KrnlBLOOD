#!/usr/bin/env python3
"""Regression tests for scripts/check_blood_architecture.py."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_blood_architecture as checker


class CheckBloodArchitectureTests(unittest.TestCase):
    def _write(self, root: Path, rel: str, content: str) -> None:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def _base_repo(self, root: Path, pkg: str = "krnl_blood") -> None:
        self._write(root, "package.blood", f'Package {{\n    name: "{pkg}"\n    version: "0.3.0"\n}}\n')
        self._write(root, "clean.blood", f"namespace {pkg}.clean\n\npub fn add(a: u64, b: u64) -> u64 {{\n    a + b\n}}\n")

    def test_clean_repo_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._base_repo(root)
            res = checker.validate_repo(root, blood_bin="/nonexistent-blood")
            self.assertTrue(res["passed"], res["failures"])
            self.assertEqual(res["filesChecked"], 1)

    def test_line_limit_failure_and_warning(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._base_repo(root)
            self._write(root, "warn.blood", "namespace krnl_blood.warn\n" + "// line\n" * 180)
            self._write(root, "fail.blood", "namespace krnl_blood.fail\n" + "// line\n" * 205)
            res = checker.validate_repo(root, blood_bin="/nonexistent-blood")
            self.assertFalse(res["passed"])
            self.assertTrue(any("krnl/file-line-limit: fail.blood" in f for f in res["failures"]))
            self.assertTrue(any("krnl/file-line-limit: warn.blood" in w for w in res["warnings"]))

    def test_namespace_prefix_mismatch_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._base_repo(root, "krnl_blood")
            self._write(root, "bad_ns.blood", "namespace kloks_blood.bad\n\npub fn x() -> () { () }\n")
            res = checker.validate_repo(root, blood_bin="/nonexistent-blood")
            self.assertFalse(res["passed"])
            self.assertTrue(any("krnl/one-namespace-per-file" in f for f in res["failures"]))

    def test_architecture_boundary_layer_inversion_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._base_repo(root, "krnl_blood")
            self._write(root, "bad_dep.blood", "namespace krnl_blood.bad_dep\n\npub fn f() -> u64 {\n    kloks_blood.clock.now()\n}\n")
            res = checker.validate_repo(root, blood_bin="/nonexistent-blood")
            self.assertFalse(res["passed"])
            self.assertTrue(any("krnl/architecture-boundary" in f and "layer inversion" in f for f in res["failures"]))

    def test_effect_audit_and_top_level_purity_fail(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._base_repo(root, "krnl_blood")
            self._write(root, "main.blood", "namespace krnl_blood.main\n\npub struct Bad { pub x: u64 }\npub fn run() -> () needs { std.sys.Fs } { () }\n")
            res = checker.validate_repo(root, blood_bin="/nonexistent-blood")
            self.assertFalse(res["passed"])
            self.assertTrue(any("krnl/top-level-purity" in f for f in res["failures"]))
            self.assertTrue(any("krnl/effect-audit" in f for f in res["failures"]))

    def test_polling_fails_in_non_test_code(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._base_repo(root, "krnl_blood")
            self._write(root, "poller.blood", "namespace krnl_blood.poller\n\npub fn run() -> () { on_tick() }\n")
            res = checker.validate_repo(root, blood_bin="/nonexistent-blood")
            self.assertFalse(res["passed"])
            self.assertTrue(any("krnl/no-polling" in f for f in res["failures"]))

    def test_duplicate_struct_warns(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._base_repo(root, "krnl_blood")
            fields = "    pub id: str\n    pub name: str\n    pub status: str\n    pub version: u64\n"
            self._write(root, "a.blood", f"namespace krnl_blood.a\npub struct Alpha {{\n{fields}}}\n")
            self._write(root, "b.blood", f"namespace krnl_blood.b\npub struct Beta {{\n{fields}}}\n")
            res = checker.validate_repo(root, blood_bin="/nonexistent-blood")
            self.assertTrue(res["passed"])
            self.assertTrue(any("krnl/duplicate-struct" in w for w in res["warnings"]))


if __name__ == "__main__":
    unittest.main()
