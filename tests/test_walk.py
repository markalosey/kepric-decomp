"""The walk as a test — the CLI lane's marker-gated e2e walk.

Purpose:
    Walk the INSTALLED surface end-to-end, the blind walk unified
    into the framework (amendment 76's sitting 2, the scope reduced
    by amendment 77 — the ruling party deleted scripts/, the script
    era's residue retired): a module-scoped fixture globs the built
    wheel (dist/kepric_decomp-*.whl), births a fresh throwaway venv
    under pytest's tmp home, pip-installs the wheel, puts the
    console script's directory on the child PATH, births moho's
    throwaway ground (the effort dir, its .junro/ heart, the
    stranger's junro.json guess, the empty dir) inside the same tmp
    home, and hashes the record at birth; the asks fire as exact
    argv lists (never shell strings) — 1a/1b both entry forms
    identical, the fat ask refused doctrine-shaped with the three
    items cited, 3a/3b/3c the store check's three accept branches
    identical, the stumbles 4a-4f (the hyphen, the flag form, the
    unreadable file, the wrong-form store, the cue flip, the
    apply-all floor at the FIXED render), and the quickstart's
    command sourced from README.md at test time (the doc-drift
    pin); the record's sha256 at the close proves the never-writer
    law inside the test, and the log artifact retained at
    dist/walk-log.txt as the asks fire.

Refuses when:
    The wheel is absent (dist/kepric_decomp-*.whl) — the fixture
    fails loud with the teaching line "run make walk or uv build
    first", never a silent skip. The walk marker gates the module
    and the tree's addopts deselect it by default — the CI's plain
    battery run never touches it (make walk fires the fresh build
    and the marker together, the tag-gate's one command).

Re-run:
    make walk (uv build, then uv run pytest -m walk); deterministic
    — the same wheel and the same asks returning the same bytes
    every time; the venv and the throwaway ground cleaned by
    pytest at the session's close.

Touches:
    tests/test_walk.py alone; the log artifact written to
    dist/walk-log.txt (the evidence retained on disk), the
    throwaway venv and ground under pytest's tmp home — no real
    store ever touched, no store byte ever written.

Provenance:
    jikko (execute), packet public/walk-test, effort
    kepric-decomp-release, 2026-12-02 — the asks' texts verbatim
    from moho's blind walk (reports/public/walk.md the script
    source, dist/walk-log.txt the fired evidence), the 4f literal
    the FIXED render (amendment 76's sitting 1 — the dangling
    colon dead, the unnamed-N pin's literal), the log's argv echo
    shlex-joined (amendment 75's cosmetic artifact dead), the
    tmp-home discipline the framework's own.
"""

import hashlib
import os
import pathlib
import re
import shlex
import subprocess
import sys
from dataclasses import dataclass

import pytest

pytestmark = pytest.mark.walk

TREE = pathlib.Path(__file__).resolve().parent.parent

# --- the asks' texts, moho's bytes verbatim (the blind walk's source) ---

THIN_TEXT = "prune the dead links from the readme before the tag"

FAT_TEXT = (
    "Batch the release chores in one sitting:\n"
    "1. regenerate the gallery from the manifest\n"
    "2. bump the version constant in the module\n"
    "3. write the changelog entry for the tag"
)

STORE_TASK = "record the sizing verdict in the effort's notes"

INLINE_THREE = "(1) survey the pins (2) draft the shape (3) record the map"

APPLY_ALL_EIGHT = "apply all eight items"

# moho's stranger's guess at a record — the README names the format,
# publishes no schema; the guess is the walk's honest data, and the
# fired log proves it readable at all three accept branches.
STRANGERS_GUESS = """{
  "plan": {
    "stages": [
      {"id": "draft", "increments": [{"id": "gate"}]}
    ]
  }
}
"""

# --- the doctrine literals, the fired log's bytes verbatim ---

EXPECTED_CEILING_LINE = (
    "Expected: at most 2 work items per dispatch "
    "(the policy ceiling, max_p=2)\n"
)

NEXT_ACTION_REFUSE_LINE = (
    "Next-action: decompose the dispatch into separate dispatches "
    "of one work item each, one at a time (the ceiling, max_p=2, "
    "is policy)\n"
)

PASS_VERDICT = (
    EXPECTED_CEILING_LINE
    + "Found: 0 work items counted (no list dialects counted)\n"
    + "Next-action: proceed with the dispatch (one sized ask)\n"
    + "Exit: 0\n"
)

FAT_REFUSAL = (
    EXPECTED_CEILING_LINE
    + "Found: 3 work items counted from numbered lines: "
    + "regenerate the gallery from the manifest; "
    + "bump the version constant in the module; "
    + "write the changelog entry for the tag\n"
    + NEXT_ACTION_REFUSE_LINE
    + "Exit: 1\n"
)

INLINE_REFUSAL = (
    EXPECTED_CEILING_LINE
    + "Found: 3 work items counted from inline markers: "
    + "survey the pins; draft the shape; record the map\n"
    + NEXT_ACTION_REFUSE_LINE
    + "Exit: 1\n"
)

# the fixed render — the unnamed-N edge's found line, the citation
# arm omitted (amendment 76's sitting 1, the battery pin's
# literal): no dangling colon at the walk's own 4f.
APPLY_ALL_FIXED_RENDER = (
    EXPECTED_CEILING_LINE
    + "Found: 8 work items counted from the apply-all declaration\n"
    + NEXT_ACTION_REFUSE_LINE
    + "Exit: 1\n"
)

# the purity refusal — the signal arc's second refusal class (the
# resolution-state rule, Q-release-accumulator's ruling): the
# offloaded choice refused under the cues, the class split named.
PURITY_TEXT = (
    "Either the field serves a truthful value for bridge outputs or "
    "it is absent from the bridge output shape (your design choice, "
    "named in the report). Land the bridge output change with its "
    "tests this sitting."
)

PURITY_REFUSAL = (
    "Expected: one kind per dispatch: a decision dispatch or an "
    "action dispatch (an offloaded choice is a decision dispatch's "
    "work inside an action dispatch - the purity law)\n"
    + 'Found: 1 work item counted from the unresolved choice: '
    + 'Either the field serves a truthful value for bridge outputs '
    + 'or it is absent from the bridge output shape; the offload '
    + 'phrase "your design choice" names the state unresolved\n'
    + "Next-action: decompose into the decision dispatch (route the "
    + "choice to the ruling party, one ruling sought) and the "
    + "action dispatches (one sized ask each)\n"
    + "Exit: 1\n"
)

USAGE_REFUSAL = (
    "Expected: a well-formed ask — the text argument, or --file "
    "PATH, or --store STORE with the task\n"
    "Found: unrecognized arguments: --max_p\n"
    "Next-action: pass one density ask; see --help for the forms\n"
)

WRONG_FORM_REFUSAL = (
    "Expected: a store in one of the three accepted forms: "
    "the effort directory, its .junro/ directory, or the junro.json "
    "file\n"
    "Found: a directory with no .junro/ effort record\n"
    "Next-action: pass the effort directory, its .junro/ directory, "
    "or the junro.json file as the store\n"
    "Exit: 1\n"
)


@dataclass
class Walklane:
    """Walklane carries the installed surface — the throwaway venv
    with the wheel installed, the console script, the child PATH,
    the throwaway ground, the record's birth hash, and the log's
    writer."""

    console: str
    python: str
    env: dict[str, str]
    home: pathlib.Path
    effort: pathlib.Path
    record: pathlib.Path
    empty_dir: pathlib.Path
    birth_sha: str
    log: pathlib.Path
    lines: list[str]

    def ask(self, label: str, argv: list[str]) -> subprocess.CompletedProcess[str]:
        """Ask fires one argv at the installed surface — the output,
        the exit marker, and the evidence recorded in the log."""
        fired = subprocess.run(
            argv, env=self.env, capture_output=True, text=True, check=False
        )
        self.lines.append(f"=== {label} ===")
        self.lines.append(f"$ {shlex.join(argv)}")
        for stream in (fired.stdout, fired.stderr):
            if stream:
                self.lines.append(stream.rstrip("\n"))
        self.lines.append(f"[exit {fired.returncode}]")
        self.log.write_text("\n".join(self.lines) + "\n", encoding="utf-8")
        return fired

    def close(self, end_sha: str) -> None:
        """Close the walk's log — the sha at the end, the byte-proof
        line, the walk's close marker."""
        self.lines.append(
            "=== THE CLOSE — the record's sha256 again, the byte-proof ==="
        )
        self.lines.append(f"the record's sha256 at the walk's end: {end_sha}")
        self.lines.append(
            "[byte-proof: identical — the check never wrote the store]"
        )
        self.lines.append("=== THE WALK FIRED WHOLE ===")
        self.log.write_text("\n".join(self.lines) + "\n", encoding="utf-8")


@pytest.fixture(scope="module")
def walk_lane(tmp_path_factory: pytest.TempPathFactory) -> Walklane:
    """Walk the installed lane — the fixture globs the wheel, births
    the throwaway venv and the ground, and opens the log (the
    venv's bin/ is the POSIX layout: this darwin tree and the
    CI's ubuntu lane)."""
    wheels = sorted((TREE / "dist").glob("kepric_decomp-*.whl"))
    assert wheels, (
        "the wheel is absent (dist/kepric_decomp-*.whl) — "
        "run make walk or uv build first"
    )
    wheel = wheels[-1]
    home = tmp_path_factory.mktemp("kepric-decomp-walk")
    venv_dir = home / "venv"
    born = subprocess.run(
        [sys.executable, "-m", "venv", str(venv_dir)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert born.returncode == 0, born.stderr
    python = venv_dir / "bin" / "python"
    installed = subprocess.run(
        [str(python), "-m", "pip", "install", str(wheel)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert installed.returncode == 0, installed.stderr
    console = venv_dir / "bin" / "kepric-decomp"
    assert console.is_file(), (
        "the console script is absent from the venv's bin/ — the "
        "wheel's entry point did not install"
    )
    effort = home / "throwaway-effort"
    heart = effort / ".junro"
    heart.mkdir(parents=True)
    record = heart / "junro.json"
    record.write_text(STRANGERS_GUESS, encoding="utf-8")
    empty_dir = home / "empty-dir"
    empty_dir.mkdir()
    birth_sha = hashlib.sha256(record.read_bytes()).hexdigest()
    env = dict(os.environ)
    env["PATH"] = str(venv_dir / "bin") + os.pathsep + env.get("PATH", "")
    return Walklane(
        console=str(console),
        python=str(python),
        env=env,
        home=home,
        effort=effort,
        record=record,
        empty_dir=empty_dir,
        birth_sha=birth_sha,
        log=TREE / "dist" / "walk-log.txt",
        lines=[
            "=== tests/test_walk.py — the walk as the marker-gated "
            "test (amendment 77: the script era retired) ===",
            f"the wheel by glob: {wheel.name}",
            "=== SETUP — the fresh throwaway venv, the wheel "
            "installed by glob ===",
            f"the record's sha256 at birth: {birth_sha}",
        ],
    )


# --- the asks, the fired log's shapes verbatim ---


def test_ask_1_both_forms_identical_pass(walk_lane: Walklane) -> None:
    """Ask 1 — both entry forms, the thin text: identical pass bytes."""
    script = walk_lane.ask(
        "ASK 1a — the console script",
        [walk_lane.console, THIN_TEXT],
    )
    module = walk_lane.ask(
        "ASK 1b — the module form (the README: \"The module form does the same\")",
        [walk_lane.python, "-m", "kepric_decomp", THIN_TEXT],
    )
    assert script.returncode == 0
    assert module.returncode == 0
    assert script.stdout == PASS_VERDICT
    assert module.stdout == script.stdout


def test_ask_2_the_fat_ask_refused_doctrine_shaped(
    walk_lane: Walklane,
) -> None:
    """Ask 2 — the fat ask, one argv element: exit 1, the found
    line citing the three items verbatim."""
    fired = walk_lane.ask(
        "ASK 2 — the fat ask (the multi-line quote, one argv element)",
        [walk_lane.console, FAT_TEXT],
    )
    assert fired.returncode == 1
    assert fired.stdout == FAT_REFUSAL


def test_ask_3_the_store_checks_three_accept_branches_identical(
    walk_lane: Walklane,
) -> None:
    """Ask 3 — the store check's three accept branches: identical
    pass verdicts, exit 0, at the throwaway ground."""
    branches: tuple[tuple[str, pathlib.Path], ...] = (
        ("ASK 3a — accept branch 1, the effort directory", walk_lane.effort),
        (
            "ASK 3b — accept branch 2, the .junro/ directory itself",
            walk_lane.effort / ".junro",
        ),
        ("ASK 3c — accept branch 3, the junro.json file", walk_lane.record),
    )
    verdicts: list[str] = []
    for label, store in branches:
        fired = walk_lane.ask(
            label, [walk_lane.console, "--store", str(store), STORE_TASK]
        )
        assert fired.returncode == 0
        assert fired.stdout is not None
        verdicts.append(fired.stdout)
    assert verdicts[0] == verdicts[1] == verdicts[2] == PASS_VERDICT


def test_ask_4a_the_hyphen_stumble_is_pythons_own(walk_lane: Walklane) -> None:
    """Ask 4a — the hyphen stumble: Python's own error, the gate
    never loaded, exit 1."""
    fired = walk_lane.ask(
        "ASK 4a — stumble 1, the hyphen",
        [walk_lane.python, "-m", "kepric-decomp", THIN_TEXT],
    )
    assert fired.returncode == 1
    assert fired.stderr is not None
    assert "No module named kepric-decomp" in fired.stderr


def test_ask_4b_the_flag_form_stumble_doctrine_shaped(
    walk_lane: Walklane,
) -> None:
    """Ask 4b — the flag-form stumble: exit 1 doctrine-shaped, the
    unrecognized argument as the Found content."""
    fired = walk_lane.ask(
        "ASK 4b — stumble 2, the flag form",
        [walk_lane.console, "--max_p", "3", THIN_TEXT],
    )
    assert fired.returncode == 1
    assert fired.stderr == USAGE_REFUSAL


def test_ask_4c_the_unreadable_file_exits_two(walk_lane: Walklane) -> None:
    """Ask 4c — the unreadable file: exit 2, the operational lane,
    doctrine-shaped."""
    missing = walk_lane.home / "does-not-exist.txt"
    fired = walk_lane.ask(
        "ASK 4c — stumble 3, the unreadable file",
        [walk_lane.console, "--file", str(missing)],
    )
    assert fired.returncode == 2
    assert fired.stderr == (
        f"Expected: a readable text file at {missing}\n"
        "Found: the file could not be read\n"
        "Next-action: check the path and pass a readable file\n"
    )


def test_ask_4d_the_wrong_form_store_refused(walk_lane: Walklane) -> None:
    """Ask 4d — the wrong-form store: exit 1, the wrong form named
    in the Found line."""
    fired = walk_lane.ask(
        "ASK 4d — stumble 4, the wrong-form store",
        [walk_lane.console, "--store", str(walk_lane.empty_dir), STORE_TASK],
    )
    assert fired.returncode == 1
    assert fired.stdout == WRONG_FORM_REFUSAL


def test_ask_4e_the_cue_flip_zero_then_three(walk_lane: Walklane) -> None:
    """Ask 4e — the cue flip: zero cues-off pass, three cues-on
    refusal — the count turning on the cue switch exactly as the
    README's table promises."""
    uncued = walk_lane.ask(
        "ASK 4e — stumble 5, first fire, cues off",
        [walk_lane.console, INLINE_THREE],
    )
    assert uncued.returncode == 0
    assert uncued.stdout == PASS_VERDICT
    cued = walk_lane.ask(
        "ASK 4e — second fire, cues on",
        [walk_lane.console, "--cues", INLINE_THREE],
    )
    assert cued.returncode == 1
    assert cued.stdout == INLINE_REFUSAL


def test_ask_4f_the_apply_all_floor_the_fixed_render(
    walk_lane: Walklane,
) -> None:
    """Ask 4f — the apply-all floor under the cues: 8 counted, the
    FIXED render — the citation arm omitted, no dangling colon
    (amendment 76's sitting 1, the unnamed-N pin's literal)."""
    fired = walk_lane.ask(
        "ASK 4f — stumble 6, the apply-all floor under the cues",
        [walk_lane.console, "--cues", APPLY_ALL_EIGHT],
    )
    assert fired.returncode == 1
    assert fired.stdout == APPLY_ALL_FIXED_RENDER


def test_ask_5_the_offloaded_choice_refused(walk_lane: Walklane) -> None:
    """Ask 5 — the purity law: the offloaded choice refused under
    the cues, the class split named (the signal arc's walk ask,
    amendment 106's build)."""
    fired = walk_lane.ask(
        "ASK 5 — the offloaded choice under the cues",
        [walk_lane.console, "--cues", PURITY_TEXT],
    )
    assert fired.returncode == 1
    assert fired.stdout == PURITY_REFUSAL


def test_pin_doc_drift_at_the_quickstarts_command(
    walk_lane: Walklane,
) -> None:
    """Pin the doc drift at the quickstart's command — the ask
    sourced from README.md at test time and fired as written; the
    pass verdict the honest shape (the docs drift → the test
    fails)."""
    readme = (TREE / "README.md").read_text(encoding="utf-8")
    section = re.search(r"## Quickstart.*?(?=\n## )", readme, re.DOTALL)
    assert section is not None, (
        "the README's quickstart section is absent — the docs drifted"
    )
    match = re.search(r'kepric-decomp "([^"]+)"', section.group(0))
    assert match is not None, (
        "the quickstart teaches no console-script ask — the docs drifted"
    )
    fired = walk_lane.ask(
        "THE DOC-DRIFT PIN — the quickstart's command, sourced from "
        "README.md at test time",
        [walk_lane.console, match.group(1)],
    )
    assert fired.returncode == 0
    assert fired.stdout == PASS_VERDICT


def test_the_byte_proof_the_record_never_written(walk_lane: Walklane) -> None:
    """The byte-proof — the record's sha256 identical at the
    close, the never-writer law proven inside the test."""
    after = hashlib.sha256(walk_lane.record.read_bytes()).hexdigest()
    assert after == walk_lane.birth_sha, (
        "the record's bytes moved — the never-writer law broken"
    )
    walk_lane.close(after)
