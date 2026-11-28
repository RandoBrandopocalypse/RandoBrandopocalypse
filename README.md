# Turnkey AI Sovereignty for Skeptics

Most everyday people are hesitant to let autonomous AI agents into their lives—and they're right to be. Unchecked agents burn money on runaway tokens, fall for internet scams and indirect prompt injections, and take irreversible actions without human accountability.

**Turnkey AI Sovereignty** is an open-source, zero-dependency, contract-bound safety stack that gives normal people **99% of the leverage of a multi-agent workforce** while keeping **100% of the privacy, cost control, and human sign-off**.

## The Three-Layer Stack

| Layer | Repository | What It Protects |
| :--- | :--- | :--- |
| **1. Fleet Control Plane** | [`org-alignment`](https://github.com/RandoBrandopocalypse/org-alignment) | **Your Wallet & Attention.** Compresses always-loaded agent charters to ≤150 words (`Usage = W × R × S`), eliminates noisy room-wake cascades, enforces atomic file locks (`claim.sh`), and funnels changes through one binding human `Approve` tap. |
| **2. Epistemic Firewall** | [`no-bullshit-goggles`](https://github.com/RandoBrandopocalypse/no-bullshit-goggles) | **Your Truth & Security.** Write-locks user intent (`G0`), runs deterministic Python verification (`goggles_lint.py` with three-state `true \| false \| unknown` scanning, DOM quote checks, and MinHash deduplication), quarantines rejected hype in **The Incinerator** (`B0–B4` append-only ledger), and emits closed `nbg.handoff/1` JSON contracts. |
| **3. Contract-Bound Execution** | [`brokerage-tax-desk`](https://github.com/RandoBrandopocalypse/brokerage-tax-desk) | **Your Money & Irreversible Actions.** Reference implementation proving safe financial automation: refuses to run without an unexpired `nbg.handoff/1` contract, halts and emits a typed `GAP` request whenever live external state is `null`, checks 61-day wash-sale windows, and stops at `stage` (`previewId`) until a human explicitly approves. |

## Core Design Principles

1. **Deterministic Code Over Prompt Hopes:** Schemas (`additionalProperties: false`), quote verification, wash-sale windows, and token budgets are enforced in standard-library Python—never left to model vibes.
2. **Null-Fill Prohibition (`GAP` Over Guessing):** If an agent doesn't have live verified data (like external IRA balances or unverified account state), it halts cleanly and asks rather than hallucinating defaults.
3. **Human-in-the-Loop Sovereignty:** Agents research, verify, rank, and stage; humans hold the keys to money, external posts, logins, and final execution.
