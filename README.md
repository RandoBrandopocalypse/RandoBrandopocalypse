# keymaker

*This is not the résumé of a finished career.*

I'm Brandon. I'm not a programmer. I'm an architect who directs AI builders, and I hold their work to checks a person can read: tests, primary sources, and a human yes before anything irreversible. This profile is that work so far, in public, and I keep adding to it.

![status: experimental](https://img.shields.io/badge/status-experimental-orange) ![active development](https://img.shields.io/badge/active-development-blue) [![tests](https://github.com/RandoBrandopocalypse/RandoBrandopocalypse/actions/workflows/tests.yml/badge.svg)](https://github.com/RandoBrandopocalypse/RandoBrandopocalypse/actions/workflows/tests.yml) ![license: MIT](https://img.shields.io/badge/license-MIT-blue)

**keymaker** is my portfolio of small, checkable safety habits for AI agents, published as RandoBrandopocalypse. Everything here is an experimental reference design. None of it is financial, tax or legal advice.

## How the repos fit together

The repos answer four plain questions about working with AI agents:

1. **Can I trust what the agent says?** [`source-check`](https://github.com/RandoBrandopocalypse/source-check) tests an agent's claims against the real source before anyone acts on them.
2. **Can the agent do something I can't undo?** [`virgil-gate`](https://github.com/RandoBrandopocalypse/virgil-gate) stages the action for a person to approve. It never executes anything.
3. **Will several agents step on each other?** [`org-alignment`](https://github.com/RandoBrandopocalypse/org-alignment) gives a team of agents short charters, one approval rule, and a claim lock so two agents don't do the same job.
4. **What habits should the agents carry?** [`keymaker-skills`](https://github.com/RandoBrandopocalypse/keymaker-skills) holds portable agent skills (standard SKILL.md folders).

Alongside those, [`post-quantum-hygiene`](https://github.com/RandoBrandopocalypse/post-quantum-hygiene) covers security hygiene: which services already use post-quantum key exchange. [`blorp-industries`](https://github.com/RandoBrandopocalypse/blorp-industries) holds my public writing samples on operating rules for agent teams, plus public-data actors.

## Start here

[**post-quantum-hygiene**](https://github.com/RandoBrandopocalypse/post-quantum-hygiene) is the most practical piece today: free skills and a shell script with offline tests, plus a hand-run live check, that check which services already use post-quantum key exchange, and help you keep long-lived secrets off the ones that do not yet. Its facts are dated and labeled, and every source is listed. The latest published release is [v1.2](https://github.com/RandoBrandopocalypse/post-quantum-hygiene/releases/tag/v1.2).

## The loop

keymaker is grounded in Peter Drucker's feedback-analysis discipline: write down what you expect before you act, then compare it with what really happened. Here every step is a tool or a test:

1. **Expectation:** write down what should be true, and what would prove it wrong.
2. **Primary check:** check it against real, primary sources (`source-check`), never a sales page or another agent's word.
3. **Miss:** when reality differs, log the miss privately instead of explaining it away.
4. **Draft skill:** turn a miss that can repeat into a drafted rule or skill, staged as a draft and never a live edit.
5. **Human approve:** a person approves the draft, and anything irreversible (`virgil-gate` stages; it never executes).

Inspiration: Andrej Karpathy's emphasis on clarity and Lauren Tan's pstack verification-first loop. Neither is affiliated with or has endorsed this work.

## The repos

| Repo | Role in one line | Status |
| :--- | :--- | :--- |
| [`post-quantum-hygiene`](https://github.com/RandoBrandopocalypse/post-quantum-hygiene) | Skills and a shell script that check which services use post-quantum key exchange, and help keep long-lived secrets off those that do not. | [v1.2](https://github.com/RandoBrandopocalypse/post-quantum-hygiene/releases/tag/v1.2), the latest tagged release (Dec 2026) |
| [`source-check`](https://github.com/RandoBrandopocalypse/source-check) | The primary check: a skill and standard-library helpers that test an agent's claim against real sources, with signed, expiring hand-off contracts and a private audit log. `python3 demo.py` runs the loop offline. | Experimental |
| [`virgil-gate`](https://github.com/RandoBrandopocalypse/virgil-gate) | A stage-only gate: it validates the signed contract first, returns `GAP_REQUIRED` with zero staged actions when anything is missing or unverified, enforces limits in Python, and stops for a human. `python3 demo.py` shows eight cases. | Experimental |
| [`org-alignment`](https://github.com/RandoBrandopocalypse/org-alignment) | Templates for a team of agents (short charters, one A0/A1/A2 approval rule, a weekly hygiene routine) and `claim_lock.py`, a standard-library claim lock so two agents don't do the same job. | Experimental |
| [`keymaker-skills`](https://github.com/RandoBrandopocalypse/keymaker-skills) | Portable agent skills (standard SKILL.md folders). It holds 43 skills, including `burn-down-funnel-public`, which funnels projects into 5 → 3 → 1 and gives every task one owner. | Experimental |
| [`blorp-industries`](https://github.com/RandoBrandopocalypse/blorp-industries) | Operating-rules writing samples for AI agent teams, plus the source for fifteen public-data Apify Actors. A separate portfolio, not part of the keymaker loop. | Portfolio |
| [`brokerage-tax-desk`](https://github.com/RandoBrandopocalypse/brokerage-tax-desk) | Archived early prototype. Not maintained; superseded by `virgil-gate`. | Archived |

Each of the four keymaker tools (`source-check`, `virgil-gate`, `org-alignment`, `keymaker-skills`) has a `tests/` folder and a GitHub Actions workflow that runs it. `post-quantum-hygiene` runs an offline lint and a stubbed script test in CI, and ships a live suite (`tests/run-tests.sh`) that you run yourself: it makes real connections, so its results can change when a provider upgrades.

## What this does NOT do

- It does not make agents safe for real money, and it has not been reviewed by a CPA, lawyer or security auditor.
- It does not execute, pay, post or file anything. The most it does is *stage* a plan for a person to approve.
- It does not enforce token budgets or cut usage by any measured amount; the charter template only asks for short instructions.
- The skills are instructions, not enforcement. Only the scripts are code, and most of the claims they make have a test.
- The contract signature (HMAC) stops edits by anyone without the key; it does not stop someone who has your key.

## Principles

1. **Check against the real source** before saying "done", and label anything unchecked as unverified.
2. **Missing data means stop and ask** (`GAP`), never guess.
3. **Humans approve anything irreversible.** Agents may research, compute and stage.
4. **Lessons become drafts, not live edits.** No agent rewrites its own skills.

License: MIT (see [LICENSE](LICENSE)). Corrections are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md). Security reports: [SECURITY.md](SECURITY.md).
