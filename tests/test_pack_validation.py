"""
Template-pack validator tests for canon #15 — Hub and Spoke AI Chatbot.

Verifies:
  - README + LICENSE present and well-formed
  - All 5 hub/spoke content surfaces exist (Archive, Build, creative, Doc, Exports)
  - Each content surface has at least one file
  - No GITHUB PERSONAL ACCESS TOKEN folder leaked in (security check)
"""
from pathlib import Path

ROOT = Path(__file__).parent.parent
SURFACES = ["Archive", "Build", "creative", "Doc", "Exports"]


class TestRepoStructure:
    def test_readme_exists(self):
        assert (ROOT / "README.md").exists()

    def test_readme_has_h1(self):
        assert (ROOT / "README.md").read_text(encoding="utf-8").strip().startswith("#")

    def test_readme_mentions_hub_and_spoke(self):
        c = (ROOT / "README.md").read_text(encoding="utf-8").lower()
        assert "hub" in c and "spoke" in c

    def test_license_exists(self):
        assert (ROOT / "LICENSE").exists()

    def test_license_is_mit(self):
        c = (ROOT / "LICENSE").read_text(encoding="utf-8")
        assert "MIT License" in c
        assert "Shannon Brian Kelley" in c


class TestSurfaces:
    def test_all_five_surfaces_exist(self):
        for s in SURFACES:
            d = ROOT / s
            assert d.exists() and d.is_dir(), f"missing surface: {s}"

    def test_each_surface_has_content(self):
        for s in SURFACES:
            d = ROOT / s
            files = list(d.iterdir())
            assert len(files) > 0, f"empty surface: {s}"


class TestSecurity:
    def test_no_github_token_folder(self):
        for d in ROOT.rglob("*"):
            n = d.name.upper()
            assert "GITHUB" not in n or "TOKEN" not in n, f"possible token leak: {d}"

    def test_no_env_files(self):
        envs = list(ROOT.rglob(".env"))
        assert not envs, f"committed .env files: {envs}"


class TestRepoCleanliness:
    def test_no_pycache(self):
        assert not (ROOT / "__pycache__").exists()

    def test_no_stray_pyc_files(self):
        pycs = [p for p in ROOT.rglob("*.pyc") if "__pycache__" not in str(p)]
        assert not pycs
