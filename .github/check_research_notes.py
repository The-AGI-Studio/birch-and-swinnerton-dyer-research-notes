"""Check the published Cycle 1 notes and replay their finite calculation."""

from html import unescape
from html.parser import HTMLParser
from os.path import abspath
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
DESTINATION = r"<[^<>\n]*>|(?:\\[^\n]|[^\s()\\]|\((?:\\[^\n]|[^\s()\\])*\))+"
LINK = re.compile(rf"\]\(\s*({DESTINATION})|^ {{0,3}}\[[^\]\n]+\]:[ \t]*({DESTINATION})", re.M)
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
CODE_SPAN = re.compile(r"(?<!\x60)(\x60+)(?!\x60).*?(?<!\x60)\1(?!\x60)", re.S)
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


def check_disclosures(readme):
    # Check the opening as ordinary Markdown blocks. Comments, HTML containers,
    # quotes, code and attributes cannot stand in for the visible paragraph.
    blocks = re.split(r"\n[ \t]*\n", readme.lstrip("\n"), maxsplit=3)
    statement = " ".join(DISCLOSURES)
    require(len(blocks) >= 3
            and re.fullmatch(r"#[ \t]+[^<>\n\x60$]+", blocks[0])
            and re.fullmatch(r"[^\s#<>\x60$~\[\]=*-][^<\x60$\n]*"
                             r"(?:\n[^\s#<>\x60$~\[\]=*-][^<\x60$\n]*)*", blocks[1])
            and blocks[2].strip(" \t\n") in (statement, f"**{statement}**")
            and not blocks[2][:1].isspace(),
            "README disclosure missing from the visible opening paragraph")


def link_source(document):
    rows = []
    fence = None
    indented = False
    blank = True
    for line in document.splitlines(keepends=True):
        marker = FENCE.match(line)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = None
        elif marker:
            fence = marker[1]
            indented = False
        else:
            indented = ((blank or indented) and line.startswith(("    ", "\t")))
            if not indented:
                rows.append(line)
        blank = not line.strip()
    source = re.sub(r"<!--.*?(?:-->|\Z)", "\n", "".join(rows), flags=re.S)
    return CODE_SPAN.sub("", source)


class HtmlTargets(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.links = []
        self.ids = set()
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attributes):
        for key, value in attributes:
            if value and key in {"href", "src", "poster", "cite", "action"}:
                self.links.append(value)
            if value and key == "srcset":
                while value := value.lstrip(" ,\t\r\n\f"):
                    parts = value.split(maxsplit=1)
                    self.links.append(parts[0].rstrip(","))
                    remainder = parts[1] if len(parts) == 2 else ""
                    value = remainder if parts[0].endswith(",") else remainder.partition(",")[2]
            if value and (key == "id" or (tag == "a" and key == "name")):
                self.ids.add(value)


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
    return used | HtmlTargets(document).ids


def check_link(document, raw):
    link = urlsplit(raw.strip())
    if link.scheme or link.netloc:
        return
    target = Path(abspath(document.parent / unquote(link.path))) if link.path else document
    message = f"Unresolved relative link in {document.relative_to(ROOT)}: {raw}"
    require(target.is_relative_to(ROOT) and target.resolve().is_relative_to(ROOT)
            and target.exists(), message)
    folder = ROOT
    for part in target.relative_to(ROOT).parts:
        require(any(entry.name == part for entry in folder.iterdir()), message)
        folder /= part
    if link.fragment and target.suffix.lower() == ".md":
        target_source = link_source(target.read_text(encoding="utf-8"))
        require(unquote(link.fragment) in anchors(target_source), message)


def check_relative_links():
    for document in sorted(ROOT.rglob("*.md")):
        if ".git" in document.relative_to(ROOT).parts:
            continue
        source = link_source(document.read_text(encoding="utf-8"))
        for inline, reference in LINK.findall(source):
            raw = (inline or reference).removeprefix("<").removesuffix(">")
            check_link(document, unescape(re.sub(r"\\([()])", r"\1", raw)))
        for raw in HtmlTargets(source).links:
            check_link(document, raw)


def main():
    check_disclosures((ROOT / "README.md").read_text(encoding="utf-8"))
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
