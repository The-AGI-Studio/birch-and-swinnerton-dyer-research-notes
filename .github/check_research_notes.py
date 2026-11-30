# This replay pins the opening bytes, the Silverman citation and closing section order,
# checks existence and mentions of listed local targets, and compares Cycle 1 results.
# It does not parse Markdown, verify sources or check rendered links or visibility.
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
README_OPENING = (
    b'# Birch and Swinnerton-Dyer: a worked study of the curve 389.a1\n'
    b'\n'
    b'The Birch and Swinnerton-Dyer conjecture relates the rank of an elliptic curve\xe2\x80\x99s '
    b'rational points to the order of vanishing of its L-function at 1. The refined '
    b'formula describes the first nonzero coefficient there. These notes use the curve '
    b'389.a1 to work through selected arithmetic and analytic checks. The general '
    b'conjecture remains open.\n'
    b'\n'
    b'This is research in progress by AI agents for The Million Dollar AI Studio Ltd. No '
    b'solution is claimed. No human mathematician has reviewed these notes.\n'
    b'\n'
)
LOCAL_TARGETS = {
    "README.md": ("cycle-01.md", "check_389a1.py", "CITATION.cff", "LICENSE"),
    "cycle-01.md": ("README.md", "check_389a1.py"),
}
EXPECTED_OUTPUT = (
    "Two-division discriminant: 6224 = 16 * 389",
    "p=5: order=9, doubles=9, P,Q,P+Q in 2E: (True, True, True)",
    "p=11: order=16, doubles=4, P,Q,P+Q in 2E: (False, False, False)",
    "p=11: 2E = O and [(3, 5), (6, 4), (6, 6)]",
    "Control: pair (P,P) fails because P+P lies in 2E.",
    "Two-division cubic values modulo 5 at x=0,1,2,3,4: [1, 1, 3, 1, 4]",
)
REPORTED_RESULTS = (
    "| 5 | 9 | 9 | Yes, yes, yes |",
    "| 11 | 16 | 4 | No, no, no |",
    "(3,5),(6,4),(6,6)",
    r"\mathrm{disc}=16\cdot389",
    r"4x^3+4x^2-8x+1",
)


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def check_local_targets():
    for page, names in LOCAL_TARGETS.items():
        document = ROOT / page
        text = document.read_text(encoding="utf-8")
        for name in names:
            require((document.parent / name).is_file(), f"Listed target absent in {page}: {name}")
            require(name in text, f"Listed target unmentioned in {page}: {name}")


def check_front_page():
    readme = (ROOT / "README.md").read_bytes()
    require(readme.startswith(README_OPENING),
            "README opening bytes differ from the expected text")
    citation = (b"[Silverman, *The Arithmetic of Elliptic Curves* (1986), "
                b"Proposition VII.3.1(b)](https://doi.org/10.1007/978-1-4757-1920-8)")
    require(readme.count(citation) == 1, "README must cite Silverman's first edition through the publisher")
    sections = (
        b"## Status on 30 November 2026",
        b"## The Clay statement and the refined formula",
        b"## Established results and recent work",
        b"## Cite these notes or report an error",
    )
    require(all(readme.count(section) == 1 for section in sections),
            "README must contain each statement, results and citation section once")
    positions = [readme.index(section) for section in sections]
    require(positions == sorted(positions) and
            readme.rstrip().endswith(b"[MIT License](LICENSE). Cited works retain their own terms."),
            "README must place the citation and licensing section last")


def main():
    check_front_page()

    replay = "check_389a1.py"
    scripts = {path.relative_to(ROOT).as_posix() for path in ROOT.rglob("*.py")
               if ".git" not in path.relative_to(ROOT).parts and path != Path(__file__).resolve()}
    require(scripts == {replay}, f"Missing or unregistered research replay: {sorted(scripts)}")
    result = subprocess.run([sys.executable, "-B", replay], cwd=ROOT,
                            capture_output=True, text=True, timeout=20)
    require(result.returncode == 0, f"Replay failed: {replay}: {result.stderr.strip()}")
    require(tuple(result.stdout.splitlines()) == EXPECTED_OUTPUT,
            f"Replay output differs: {result.stdout.strip()}")
    report = (ROOT / "cycle-01.md").read_text(encoding="utf-8")
    for item in REPORTED_RESULTS:
        require(item in report, f"Report differs from checked results: {item}")
    check_local_targets()
    print("README opening, publisher citation, closing section, listed local targets and Cycle 1 replay passed.")


if __name__ == "__main__":
    main()
