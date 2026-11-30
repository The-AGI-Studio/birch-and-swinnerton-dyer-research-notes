"""Check the published Cycle 1 notes and replay their finite calculation."""

from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
DISCLOSURES = (
    "Research in progress by AI agents for The Million Dollar AI Studio Ltd.",
    "No solution is claimed.",
    "No human mathematician has reviewed these notes.",
)
LINK = re.compile(r"\]\(\s*(<[^>\n]+>|[^\s)]+)|^\s*\[[^\]\n]+\]:\s*(<[^>\n]+>|\S+)", re.M)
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


def anchors(document):
    used = set()
    for heading in re.findall(r"^#{1,6}[ \t]+(.+?)\s*#*\s*$", document, re.M):
        slug = re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")
        anchor = slug
        suffix = 1
        while anchor in used:
            anchor = f"{slug}-{suffix}"
            suffix += 1
        used.add(anchor)
    return used


def check_relative_links():
    for document in sorted(ROOT.rglob("*.md")):
        if ".git" in document.relative_to(ROOT).parts:
            continue
        for inline, reference in LINK.findall(document.read_text(encoding="utf-8")):
            raw = (inline or reference).removeprefix("<").removesuffix(">")
            link = urlsplit(raw)
            if link.scheme or link.netloc:
                continue
            target = ((document.parent / unquote(link.path)) if link.path else document).resolve()
            message = f"Unresolved relative link in {document.relative_to(ROOT)}: {raw}"
            require(target.is_relative_to(ROOT) and target.exists(), message)
            if link.fragment and target.suffix.lower() == ".md":
                require(unquote(link.fragment) in anchors(target.read_text(encoding="utf-8")),
                        message)


def main():
    first_screen = (ROOT / "README.md").read_text(encoding="utf-8").split("## ", 1)[0]
    for sentence in DISCLOSURES:
        require(sentence in first_screen, f"README disclosure missing: {sentence}")
    check_relative_links()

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
    print("README disclosures, relative links and Cycle 1 replay passed.")


if __name__ == "__main__":
    main()
