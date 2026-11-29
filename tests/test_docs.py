"""The docs' guarantee numbers come from params; forbidden wording stays out; the manifest declares what it reads.

The README is one screen; the full documentation is docs/guide.md. Content checks read both (DOCS)."""
import pathlib

from tenure import params

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = (ROOT / "README.md").read_text(encoding="utf-8")
GUIDE = (ROOT / "docs" / "guide.md").read_text(encoding="utf-8")
DOCS = README + "\n" + GUIDE
MANIFEST = (ROOT / "tenure" / "plugin.yaml").read_text(encoding="utf-8")
CLAIM = "the same rule as a preregistered study, replayed on 6,000+ simulated agents"


def _cell(d):
    if d["capped"]:
        return "always asks"
    return f"{d['n']} in a row · {d['aoql'] * 100:.1f}% · worst {d['worst_case'] * 100:.1f}%"


def test_guarantee_table_matches_params():
    for preset in ("careful", "balanced", "fast"):
        d = params.describe(preset)
        name = f"**{preset}** (default)" if preset == "balanced" else preset
        row = f"| {name} | " + " | ".join(_cell(d[lv]) for lv in ("low", "medium", "high")) + " |"
        assert row in GUIDE, row


def test_forbidden_words_absent():
    for text in (README, GUIDE):
        low = text.lower()
        for word in ("tamper-proof", "unforgeable", "proven by the study"):
            assert word not in low
    assert "tamper-evident" in DOCS.lower()


def test_allowed_study_claim_verbatim_with_layers():
    assert CLAIM in DOCS
    assert "Carry-over is our addition; strict mode is the study." in DOCS
    for layer in ("spot checks", "two distinct sessions", "suspension"):
        assert layer in DOCS
    study = (ROOT / "docs" / "the-study.md").read_text(encoding="utf-8")
    assert CLAIM in study and "results pending" in study.lower()
    assert "does not claim that the study has confirmed the rule" in study.lower()


def test_readme_references_real_files_and_commands():
    import re
    for ref in ("docs/protocol.md", "docs/the-study.md", "docs/guide.md", "tenure/NOTICE"):
        assert (ROOT / ref).exists()
        assert ref in README
    for img in re.findall(r"docs/images/[\w.-]+", README):                # every image shown exists
        assert (ROOT / img).exists(), img
    for img in re.findall(r'src="(images/[\w.-]+)"', GUIDE):              # the guide's images, relative to docs/
        assert (ROOT / "docs" / img).exists(), img
    from tenure import cli
    subs = set(re.findall(r'subs\.add_parser\("(\w+)"', pathlib.Path(cli.__file__).read_text()))
    for s in subs:
        assert f"hermes tenure {s}" in DOCS, s


def test_manifest():
    assert "\nversion: 1.4.1\n" in MANIFEST
    assert '\nrequires_hermes: ">=0.23.0"\n' in MANIFEST
    assert "tamper-proof" not in MANIFEST.lower()
    assert (ROOT / "tenure" / "dashboard" / "manifest.json").exists()      # the dashboard is declared there
    assert "profiles/*" in README and "snapshot" in README                    # the reads disclosure, on the first screen


def test_notice_attributes_epoch_ai():
    n = (ROOT / "tenure" / "NOTICE").read_text(encoding="utf-8")
    assert "Epoch AI" in n and "CC BY 4.0" in n
