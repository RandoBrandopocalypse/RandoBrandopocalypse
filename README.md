# Hi, I'm RandoBrandopocalypse

![status: experimental](https://img.shields.io/badge/status-experimental-orange) ![active development](https://img.shields.io/badge/active-development-blue)

I build small, checkable safety habits for AI agents: check work against real sources, retry differently when something fails, and stage repeatable lessons as **drafts** a human approves. Everything here is an experimental reference design. None of it is financial, tax or legal advice.

## The repos

| Repo | What it does today | Status |
| :--- | :--- | :--- |
| [`org-alignment`](https://github.com/RandoBrandopocalypse/org-alignment) | Templates for a team of agents (short charters, one A0/A1/A2 approval rule, a weekly hygiene routine) and `claim_lock.py`, a standard-library claim lock so two agents don't do the same job. | Experimental |
| [`no-bullshit-goggles`](https://github.com/RandoBrandopocalypse/no-bullshit-goggles) | A research checklist skill plus helpers: source-tier hints, a three-state affiliate scan, a quote-in-page check, shingle Jaccard similarity for reprints, a private append-only ledger, and a validator for signed, expiring hand-off contracts. | Experimental |
| [`action-gate`](https://github.com/RandoBrandopocalypse/action-gate) | A stage-only gate: validates the signed contract first, returns `GAP_REQUIRED` with zero staged actions when anything is missing or unverified, enforces amount and count limits in Python, and stops with `requires_human_ack: true`. Example: approving a contractor quote. | Experimental |
| [`brandos-skills`](https://github.com/RandoBrandopocalypse/brandos-skills) | Portable agent skills (standard SKILL.md folders). Today: `burn-down-funnel-public`, which funnels projects into 5 → 3 → 1 and gives every task exactly one owner when you ask it to plan or triage. | Experimental |
| `brokerage-tax-desk` | Archived early prototype. Not maintained; superseded by `action-gate`. | Archived |

Every repo has a `tests/` folder and a GitHub Actions workflow that runs it.

## What this does NOT do

- It does not make agents safe for real money, and it has not been reviewed by a CPA, lawyer or security auditor.
- It does not execute, pay, post or file anything. The most it does is *stage* a plan for a person to approve.
- It does not enforce token budgets or cut usage by any measured amount; the charter template only asks for short instructions.
- The skills are instructions, not enforcement. Only the scripts are code, and each claim they make has a test.
- The contract signature (HMAC) stops edits by anyone without the key; it does not stop someone who has your key.

## Principles

1. **Check against the real source** before saying "done", and label anything unchecked as unverified.
2. **Missing data means stop and ask** (`GAP`), never guess.
3. **Humans approve anything irreversible.** Agents may research, compute and stage.
4. **Lessons become drafts, not live edits.** No agent rewrites its own skills.
