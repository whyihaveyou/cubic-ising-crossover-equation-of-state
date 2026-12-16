#!/usr/bin/env python3
"""Deterministic scope checks for the Stage 31 equation-of-state audit."""
from pathlib import Path
import hashlib
import re

ROOT = Path(__file__).resolve().parent
paper = (ROOT / "PAPER.md").read_text(encoding="utf-8")
audit = (ROOT / "STAGE31_PUBLICATION_SCOPE_AUDIT.md").read_text(encoding="utf-8")

required_files = [
    ROOT / "PAPER.md",
    ROOT / "STAGE24_EQUATION_SCOPE_AUDIT.md",
    ROOT / "STAGE29_PRESSURE_BOUNDARY_INDEPENDENT.md",
    ROOT / "STAGE30_STRICT_SUSCEPTIBILITY_INDEPENDENT.md",
    ROOT / "verify_stage29_pressure_boundary.py",
    ROOT / "verify_stage30_strict_susceptibility.py",
]
assert all(path.exists() for path in required_files)

required_paper_fragments = [
    "Conditional Theorem 1",
    "Theorem 2 (disordered-region pressure and susceptibility)",
    "Theorem 2.3 (pressure through the boundary of the susceptibility criterion)",
    "Theorem 2.4 (strict improvement of the susceptibility criterion)",
    "isotropic bulk free energy, the exact three-dimensional critical point and general integrability remain open",
    "2\\lambda C_x<1",
    "r_\\chi>1",
    "t_c(K)=\\inf\\{t\\ge0:m_+(K,t)>0\\}",
]
for fragment in required_paper_fragments:
    assert fragment in paper, fragment

required_audit_fragments = [
    "does **not** provide the isotropic three-dimensional Ising free energy",
    "The finite enumeration programs are arithmetic checks",
    "thermodynamic pressure limit",
    "Candidate A: the strict disordered crossover paper",
    "Do not call (2\\lambda C_x=1) the phase boundary",
]
for fragment in required_audit_fragments:
    assert fragment in audit, fragment

sha = hashlib.sha256((ROOT / "PAPER.md").read_bytes()).hexdigest()
assert re.fullmatch(r"[0-9a-f]{64}", sha)
assert "PAPER.md" in audit and "Stage 30" in audit

# Scope sanity checks. These are deliberately textual and do not pretend to
# verify the external planar theorems.
assert "Conditional" in paper and "Proved" in paper
assert "finite checks" in paper.lower()
assert "isotropic" in paper.lower() and "open" in paper.lower()

print("stage31 equation-of-state publication audit")
print("paper_sha256", sha)
print("required_scope_fragments", len(required_paper_fragments))
print("required_audit_fragments", len(required_audit_fragments))
print("PASS: strict crossover scope retained; isotropic solution excluded")
