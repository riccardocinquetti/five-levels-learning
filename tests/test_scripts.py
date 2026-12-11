"""Tests for the skill's helper scripts and the build tool (standard library only).

Run from the repository root:
    python -m unittest discover -s tests -v
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import urllib.error
import zipfile
from datetime import date
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "five-levels-learning"
sys.path.insert(0, str(SKILL / "scripts"))
sys.path.insert(0, str(ROOT / "tools"))

import build_skill  # noqa: E402
import check_links  # noqa: E402
import make_anki_deck  # noqa: E402
import review_schedule  # noqa: E402


def quiet(fn, *args, **kwargs):
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return fn(*args, **kwargs)


def run_on_cp1252(script: str, *args: str) -> subprocess.CompletedProcess:
    """Run a script in a new process whose stdout is cp1252 with strict errors, as on
    Windows when the output is redirected (the case `python -I` cannot fix with env vars)."""
    env = {**os.environ, "PYTHONIOENCODING": "cp1252"}
    env.pop("PYTHONUTF8", None)
    return subprocess.run([sys.executable, str(SKILL / "scripts" / script), *args],
                          capture_output=True, env=env, timeout=60)


def escaped(text: str) -> str:
    """How `errors="backslashreplace"` shows text on a cp1252 console."""
    return text.encode("cp1252", "backslashreplace").decode("cp1252")


class AnkiDeckTests(unittest.TestCase):
    def test_markdown_table_with_level_and_tags(self):
        text = ("| Domanda | Risposta | Livello | Tags |\n|---|---|---|---|\n"
                "| Cos'è un ii-V-I? | Una cadenza **II-V-I** | L2 | jazz armonia |\n")
        cards = make_anki_deck.parse(text)
        self.assertEqual(len(cards), 1)
        self.assertEqual(cards[0]["level"], "L2")
        self.assertEqual(cards[0]["tags"], ["jazz", "armonia"])

    def test_qa_blocks_in_italian_and_multiline(self):
        text = "D: Prima domanda\nsegue qui\nR: Risposta\nLivello: L3\n\nD: Seconda\nR: Due"
        cards = make_anki_deck.parse(text)
        self.assertEqual([c["front"] for c in cards], ["Prima domanda\nsegue qui", "Seconda"])
        self.assertEqual(cards[0]["level"], "L3")

    def test_json_tsv_and_semicolon_inputs(self):
        js = json.dumps([{"front": "a", "back": "b", "level": "L1", "tags": ["x"]}])
        self.assertEqual(make_anki_deck.parse(js)[0]["tags"], ["x"])
        self.assertEqual(make_anki_deck.parse("front\tback\nq1\ta1\tL4\n")[0]["level"], "L4")
        self.assertEqual(make_anki_deck.parse("Capitale d'Italia ; Roma\n")[0]["back"], "Roma")
        self.assertEqual(make_anki_deck.parse("domanda;risposta\nUno;Due\n")[0]["front"], "Uno")  # header skipped

    def test_markdown_starting_with_a_link_is_not_json(self):
        cards = make_anki_deck.parse("[Intro](https://example.com)\n\nQ: Uno?\nA: Sì")
        self.assertEqual(len(cards), 1)

    def test_fields_are_escaped_for_anki(self):
        field = make_anki_deck.to_field('"Citazione" con **grassetto**, `code`<br>riga\ttab')
        self.assertFalse(field.startswith('"'), "a leading raw quote breaks Anki's importer")
        self.assertIn("<b>grassetto</b>", field)
        self.assertIn("<code>code</code>", field)
        self.assertIn("<br>riga", field)
        self.assertNotIn("\t", field)

    def test_build_output_headers_tags_and_dedup(self):
        cards = [{"front": "q", "back": "a", "level": None, "tags": []}] * 2
        out = make_anki_deck.build(cards, "Deck::Sub", "Armonia jazz", "l2").splitlines()
        self.assertEqual(out[:5], ["#separator:tab", "#html:true", "#notetype:Basic",
                                   "#deck:Deck::Sub", "#tags column:3"])
        self.assertEqual(len(out), 6, "duplicate card should be dropped")
        self.assertEqual(out[5].split("\t")[2], "level::L2 armonia_jazz five_levels")

    def test_cli_writes_file(self):
        with tempfile.TemporaryDirectory() as d:
            src = Path(d, "c.md")
            src.write_text("Q: uno\nA: due\n", encoding="utf-8")
            self.assertEqual(quiet(make_anki_deck.main, [str(src), "-o", str(Path(d, "o.txt"))]), 0)
            self.assertEqual(len(Path(d, "o.txt").read_text(encoding="utf-8").splitlines()), 6)
            bom = Path(d, "bom.md")
            bom.write_bytes("\ufeffQ: uno\nA: due\n".encode("utf-8"))  # files saved by Windows editors
            self.assertEqual(quiet(make_anki_deck.main, [str(bom), "-o", str(Path(d, "b.txt"))]), 0)
            self.assertNotIn("\ufeff", Path(d, "b.txt").read_text(encoding="utf-8"))
            stdin = io.TextIOWrapper(io.BytesIO("Q: Perché?\nA: Così\n".encode("utf-8")), encoding="cp1252")
            with mock.patch.object(sys, "stdin", stdin):  # Windows: the console code page is not UTF-8
                self.assertEqual(quiet(make_anki_deck.main, ["-", "-o", str(Path(d, "s.txt"))]), 0)
            self.assertIn("Perché?\tCosì", Path(d, "s.txt").read_text(encoding="utf-8"))
            empty = Path(d, "e.md")
            empty.write_text("nothing here", encoding="utf-8")
            self.assertEqual(quiet(make_anki_deck.main, [str(empty)]), 1)

    def test_cli_survives_a_cp1252_console(self):
        # the file was written, then printing its non-Latin name crashed with exit code 1
        with tempfile.TemporaryDirectory() as d:
            src, out = Path(d, "c.md"), Path(d, "carte_暗号.txt")
            src.write_text("Q: uno\nA: due\n", encoding="utf-8")
            r = run_on_cp1252("make_anki_deck.py", str(src), "-o", str(out))
            self.assertEqual(r.returncode, 0, r.stderr.decode("cp1252", "replace"))
            self.assertTrue(out.is_file())
            self.assertIn(escaped(out.name), r.stdout.decode("cp1252"))


class ReviewScheduleTests(unittest.TestCase):
    def run_schedule(self, *extra):
        d = tempfile.mkdtemp()
        md, ics = Path(d, "s.md"), Path(d, "s.ics")
        args = ["--start", "2026-12-21", "--titles", "A|B|C|D", "--gap-days", "2",
                "--topic", "Jazz", "--out-md", str(md), "--out-ics", str(ics), *extra]
        self.assertEqual(quiet(review_schedule.main, args), 0)
        return md.read_text(encoding="utf-8"), ics.read_bytes()

    @staticmethod
    def table(md: str) -> list[list[str]]:
        rows = [r for r in md.splitlines() if re.match(r"^\| \d{4}-", r)]
        return [[c.strip() for c in r.strip("|").split("|")] for r in rows]

    def test_reviews_follow_intervals(self):
        md, _ = self.run_schedule()
        rows = {r[0][:10]: r for r in self.table(md)}
        self.assertIn("A (#1)", rows["2026-12-22"][2])  # +1
        self.assertIn("A (#2)", rows["2026-12-24"][2])  # +3
        self.assertIn("A (#5)", rows["2027-01-20"][2])  # +30
        reviews = sum(len(re.findall(r"\(#\d\)", r[2])) for r in rows.values())
        self.assertEqual(reviews, 4 * 5)

    def test_skip_moves_sessions_and_reviews_without_same_day_duplicates(self):
        skip = {"2026-12-24", "2026-12-25", "2026-12-26", "2026-12-31", "2027-01-01"}
        md, ics = self.run_schedule("--skip", ",".join(sorted(skip)))
        rows = self.table(md)
        self.assertFalse({r[0][:10] for r in rows} & skip, "an event landed on a skipped day")
        for r in rows:
            items = re.findall(r"(\w) \(#\d\)", r[2])
            self.assertEqual(len(items), len(set(items)), f"same item twice on {r[0]}")
        starts = re.findall(rb"DTSTART:(\d{8})", ics)
        self.assertFalse({s.decode() for s in starts} & {d.replace("-", "") for d in skip})

    def test_language_labels(self):
        md, ics = self.run_schedule("--lang", "it")
        self.assertIn("piano di studio e ripasso distanziato", md)
        self.assertIn("(lun)", md)
        self.assertIn("Ripasso Jazz:".encode(), ics)
        self.assertNotIn(b"Review", ics)

    def test_ics_is_well_formed(self):
        _, ics = self.run_schedule("--titles", "Un titolo molto lungo con accenti àèìòù e virgole, punti; e altro|B")
        self.assertTrue(ics.endswith(b"\r\n"))
        self.assertNotIn(b"\r\r", ics, "text-mode write doubled the carriage returns (Windows bug)")
        lines = ics.split(b"\r\n")[:-1]
        self.assertNotIn(b"\n", b"".join(lines), "bare LF inside the calendar")
        self.assertTrue(all(len(line) <= 75 for line in lines), "line longer than 75 octets")
        unfolded = ics.replace(b"\r\n ", b"").decode("utf-8")  # also proves folding never split a character
        self.assertEqual(unfolded.count("BEGIN:VEVENT"), unfolded.count("END:VEVENT"))
        uids = re.findall(r"^UID:(.+)$", unfolded, re.MULTILINE)
        self.assertEqual(len(uids), len(set(uids)))
        self.assertIn(r"virgole\, punti\; e altro", unfolded)

    def test_plan_file_input(self):
        with tempfile.TemporaryDirectory() as d:
            plan = Path(d, "p.json")
            plan.write_text(json.dumps([{"date": "2027-01-04", "title": "X", "minutes": 30}]), encoding="utf-8")
            args = ["--plan", str(plan), "--out-md", str(Path(d, "m.md")), "--out-ics", str(Path(d, "c.ics"))]
            self.assertEqual(quiet(review_schedule.main, args), 0)
            self.assertIn("| 2027-01-04 (Mon) | X | — | 30 |", Path(d, "m.md").read_text(encoding="utf-8"))

    def test_skip_moves_plan_sessions_too(self):
        # a --plan session on a skipped day used to stay there; only its reviews moved
        with tempfile.TemporaryDirectory() as d:
            plan, md, ics = Path(d, "p.csv"), Path(d, "m.md"), Path(d, "c.ics")
            plan.write_text("date,title,minutes\n2026-12-23,Prima,40\n2026-12-26,Seconda,30\n", encoding="utf-8")
            skip = {"2026-12-24", "2026-12-25", "2026-12-26"}
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(review_schedule.main(["--plan", str(plan), "--skip", ",".join(sorted(skip)),
                                                       "--out-md", str(md), "--out-ics", str(ics)]), 0)
            rows = {r[0][:10]: r for r in self.table(md.read_text(encoding="utf-8"))}
            self.assertFalse(set(rows) & skip, "an event landed on a skipped day")
            self.assertEqual(rows["2026-12-23"][1], "Prima")    # not on a skipped day: kept as given
            self.assertEqual(rows["2026-12-27"][1], "Seconda")  # 26 is skipped: next free day
            self.assertIn("Seconda (#1)", rows["2026-12-28"][2])  # reviews count from the new date
            self.assertNotIn(b"DTSTART:20261226", ics.read_bytes())
            self.assertIn("'Seconda': 2026-12-26 -> 2026-12-27", out.getvalue())

    def test_summary_survives_a_cp1252_console(self):
        # Windows, redirected stdout: the summary's arrow crashed the script (exit 1) after the files were written
        with tempfile.TemporaryDirectory() as d:
            md, ics = Path(d, "piano_暗号.md"), Path(d, "piano.ics")
            r = run_on_cp1252("review_schedule.py", "--start", "2026-12-21", "--titles", "Perché|暗号",
                              "--out-md", str(md), "--out-ics", str(ics))
            self.assertEqual(r.returncode, 0, r.stderr.decode("cp1252", "replace"))
            self.assertTrue(md.is_file() and ics.is_file())
            out = r.stdout.decode("cp1252")
            self.assertIn("2 study sessions", out)
            self.assertIn(escaped(md.name), out)  # what cp1252 cannot show is escaped, not fatal

    def test_bump(self):
        skip = {date(2026, 12, 25), date(2026, 12, 26)}
        self.assertEqual(review_schedule.bump(date(2026, 12, 25), skip), date(2026, 12, 27))
        self.assertEqual(review_schedule.bump(date(2026, 12, 24), skip), date(2026, 12, 24))


class CheckLinksTests(unittest.TestCase):
    def test_extract_handles_wikipedia_style_urls_and_markdown(self):
        text = ("[Mercurio](https://it.wikipedia.org/wiki/Mercurio_(astronomia)), "
                "https://it.wikipedia.org/wiki/L'Aquila. (vedi https://example.com/a). "
                "Template: https://example.com/{slug} e di nuovo https://example.com/a")
        with tempfile.TemporaryDirectory() as d:
            p = Path(d, "r.md")
            p.write_text(text, encoding="utf-8")
            urls = check_links.extract([str(p)])
        self.assertEqual(urls, ["https://it.wikipedia.org/wiki/Mercurio_(astronomia)",
                                "https://it.wikipedia.org/wiki/L'Aquila",
                                "https://example.com/a"])

    def fake(self, outcomes):
        calls = iter(outcomes)

        def request(url, method, timeout, ctx):
            outcome = next(calls)
            if isinstance(outcome, Exception):
                raise outcome
            return outcome
        return mock.patch.object(check_links, "request", side_effect=request)

    @staticmethod
    def http(code):
        return urllib.error.HTTPError("u", code, "x", {}, None)

    def test_classification(self):
        cases = [
            ([(200, "u")], "OK"),
            ([self.http(405), (200, "u")], "OK"),            # HEAD refused, GET works
            ([self.http(404)], "BROKEN"),
            ([self.http(403), self.http(403)], "BLOCKED?"),
            ([urllib.error.URLError("Tunnel connection failed: 403 Forbidden")], "PROXY"),
            ([urllib.error.URLError("Name or service not known")], "BROKEN"),
        ]
        for outcomes, expected in cases:
            with self.subTest(expected=expected), self.fake(outcomes):
                self.assertEqual(check_links.check("https://example.com", 1)["result"], expected)

    def test_exit_code_only_fails_on_broken(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d, "r.md")
            p.write_text("https://example.com/x", encoding="utf-8")
            with self.fake([urllib.error.URLError("Tunnel connection failed: 403 Forbidden")]):
                self.assertEqual(quiet(check_links.main, [str(p)]), 0)
            with self.fake([self.http(404)]):
                self.assertEqual(quiet(check_links.main, [str(p)]), 1)


    def test_output_survives_a_windows_code_page(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d, "r.md")
            p.write_text("https://ja.wikipedia.org/wiki/暗号", encoding="utf-8")
            out = io.TextIOWrapper(io.BytesIO(), encoding="cp1252")
            with self.fake([(200, "https://ja.wikipedia.org/wiki/暗号理論")]), contextlib.redirect_stdout(out):
                self.assertEqual(check_links.main([str(p)]), 0)
            out.flush()
            self.assertIn(b"OK", out.buffer.getvalue())


class SkillPackageTests(unittest.TestCase):
    def test_skill_is_valid(self):
        self.assertEqual(build_skill.validate(), [])

    def test_pointers_are_checked_in_every_packaged_file(self):
        # references/ and assets/ point to other files too (tutoring.md → the rules template)
        with tempfile.TemporaryDirectory() as d:
            copy = Path(d, SKILL.name)
            shutil.copytree(SKILL, copy, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            with open(copy / "references" / "tutoring.md", "a", encoding="utf-8") as f:
                f.write("\nSee `assets/missing_template.md`.\n")
            with open(copy / "evals" / "README.md", "a", encoding="utf-8") as f:
                f.write("\nNot packaged: `references/nowhere.md`.\n")
            self.assertEqual(build_skill.validate(copy),
                             ["references/tutoring.md points to a missing file: assets/missing_template.md"])

    def test_study_rules_template_names_parts_of_the_log_template(self):
        # the rules file tells the tutor which parts of the log to update: they must exist
        tutoring = (SKILL / "references" / "tutoring.md").read_text(encoding="utf-8")
        section = tutoring.split("## 5. The progress log", 1)[1].split("\n## 6.", 1)[0]
        log = re.search(r"```\n(.*?)```", section, re.DOTALL).group(1)
        parts = set(re.findall(r"\*\*([^*:(]+?)(?: \([^)]*\))?:\*\*", log))
        parts |= set(re.findall(r"^## (.+)$", log, re.MULTILINE))
        rules = (SKILL / "assets" / "study_rules_template.md").read_text(encoding="utf-8")
        named = set(re.findall(r'"([A-Z][\w ]*)"', rules))
        self.assertGreaterEqual(named, {"Mastered", "Shaky", "Next session", "Exams"})
        self.assertLessEqual(named, parts, f"the rules template names parts the log lacks: {named - parts}")

    def test_package_contents_and_reproducibility(self):
        names = [p.relative_to(SKILL).as_posix() for p in build_skill.files_to_pack()]
        self.assertIn("SKILL.md", names)
        self.assertFalse([n for n in names if n.startswith("evals/") or n.endswith(".pyc")])
        self.assertEqual(names, sorted(names), "order must not depend on the OS")
        self.assertEqual(build_skill.build_bytes(), build_skill.build_bytes())

    def test_crlf_checkout_builds_the_same_package(self):
        with tempfile.TemporaryDirectory() as d:
            copy = Path(d, SKILL.name)
            shutil.copytree(SKILL, copy, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            for f in copy.rglob("*"):
                if f.is_file() and f.suffix in {".md", ".py"}:
                    f.write_bytes(f.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
            self.assertEqual(build_skill.validate(copy), [])
            self.assertEqual(build_skill.build_bytes(copy), build_skill.build_bytes())

    def test_committed_package_is_up_to_date(self):
        self.assertTrue(build_skill.DIST.exists(), "dist/ package missing")
        self.assertTrue(build_skill.same_package(build_skill.DIST.read_bytes(), build_skill.build_bytes()),
                        "dist/ is stale: run python tools/build_skill.py")

    def test_check_ignores_compression_but_not_content(self):
        data = build_skill.build_bytes()
        recompressed = io.BytesIO()
        with zipfile.ZipFile(io.BytesIO(data)) as src, \
                zipfile.ZipFile(recompressed, "w", zipfile.ZIP_DEFLATED, compresslevel=1) as dst:
            for info in src.infolist():
                dst.writestr(info, src.read(info), compresslevel=1)
        self.assertTrue(build_skill.same_package(data, recompressed.getvalue()))
        changed = io.BytesIO()
        with zipfile.ZipFile(io.BytesIO(data)) as src, zipfile.ZipFile(changed, "w", zipfile.ZIP_DEFLATED) as dst:
            for info in src.infolist():
                body = src.read(info)
                dst.writestr(info, body + b"x" if info.filename.endswith("SKILL.md") else body)
        self.assertFalse(build_skill.same_package(data, changed.getvalue()))

    def test_eval_cases_are_complete(self):
        cases = sorted(p for p in (SKILL / "evals").iterdir() if p.is_dir())
        self.assertGreaterEqual(len(cases), 4)
        for case in cases:
            with self.subTest(case=case.name):
                self.assertTrue((case / "prompt.md").read_text(encoding="utf-8").strip())
                self.assertIn(f"name: {case.name}", (case / "case.yaml").read_text(encoding="utf-8"))
                graders = list((case / "graders").glob("*.md"))
                self.assertGreaterEqual(len(graders), 10)


if __name__ == "__main__":
    unittest.main()
