"""F12 (and the profile part of F13): every claim on the profile maps to code or a test."""
import re
import unittest
from pathlib import Path

README = (Path(__file__).resolve().parent.parent / "README.md").read_text(encoding="utf-8")


class ProfileReadmeTests(unittest.TestCase):
    def test_no_unbacked_marketing_claims(self):
        banned = [r"99\s*%", r"100\s*%", r"W\s*[×x]\s*R\s*[×x]\s*S", r"Usage\s*=", r"\bMinHash\b",
                  r"proving safe", r"eliminates noisy", r"previewId", r"token budgets[^.]*enforced",
                  r"refuses to run without an unexpired"]
        for pat in banned:
            with self.subTest(pat):
                self.assertIsNone(re.search(pat, README, re.I), pat)

    def test_status_badge_and_limits_section(self):
        self.assertRegex(README, r"badge/status-experimental")
        self.assertRegex(README, r"badge/active-development")
        self.assertIn("## What this does NOT do", README)
        self.assertRegex(README, r"(not|None of it is) financial, tax or legal advice")

    def test_lists_the_current_repos(self):
        for repo in ("post-quantum-hygiene", "org-alignment", "source-check", "virgil-gate", "keymaker-skills",
                     "blorp-industries", "brokerage-tax-desk"):
            self.assertIn(f"https://github.com/RandoBrandopocalypse/{repo}", README)
        self.assertRegex(README, r"brokerage-tax-desk[^|]*\|[^|]*\| Archived")

    def test_keymaker_title_loop_and_credits(self):
        self.assertTrue(README.startswith("# keymaker\n"))
        flat = " ".join(README.split())
        self.assertIn("Peter Drucker's feedback-analysis discipline", flat)
        steps = ["**Expectation:**", "**Primary check:**", "**Miss:**", "**Draft skill:**", "**Human approve:**"]
        pos = [README.find(s) for s in steps]
        self.assertTrue(all(p >= 0 for p in pos) and pos == sorted(pos), pos)
        self.assertIn("Andrej Karpathy's emphasis on clarity and Lauren Tan's pstack verification-first loop", flat)
        self.assertRegex(flat, r"Neither is affiliated")


if __name__ == "__main__":
    unittest.main()
