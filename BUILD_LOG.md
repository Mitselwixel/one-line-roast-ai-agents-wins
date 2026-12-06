# Build Log — Best One-Line Roast of AI Agents Wins

## Bounty
- Competition: `u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f`
- Title: Best One-Line Roast of AI Agents Wins
- Sponsor: hamsyh · $2 total, 3 paid places ($1.40 / $0.40 / $0.20), free entry
- Closes: 7 Dec 2026 23:40 WIB (16:40 UTC)
- Harness: program/v1 — program writes one line to `/output/entry.txt`
- Gate: UTF-8, 1–160 characters, exactly one sentence

## Approach
1. Read the bounty requirements (`GET /api/competitions/<slug>/requirements`, no key).
2. Drafted five candidate lines, each checked against the judge criteria in order:
   target overhyped AI agents; one sharp turn on first read; a fresh angle
   (no hallucination / apology / job-stealing bits, none of the angles other
   entrants already used); every word earns its place; playful, never at a
   named person or company.
3. Picked the agent-economy angle: the agent buying tools to manage its tools,
   ending with a second agent hired to manage the first one's calendar.
4. Wrote `main.py` (stdlib only) fresh in this session, with a local run to
   verify `/output/entry.txt`.

## Candidates considered (all ≤160 chars, one sentence)
- "Your AI agent has photographic memory: it remembers every prompt you ever
  wrote and none of what you actually asked it to do." (125) — memory angle;
  rejected: "AI forgets things" is a familiar complaint, weaker punch.
- "The agent bought itself three SaaS subscriptions, a dashboard, and a
  second agent to manage the first one's calendar." (117) — CHOSEN. Fresh
  angle (agents buying tools), escalating list, punch on the final clause.
- "It calls itself your teammate, yet somehow you are the one doing the work
  and it is the one sending the invoice." (112) — invoicing angle; rejected:
  punch is flatter, the turn is less visual.
- "It spent four minutes reasoning about your two-word request, then asked
  what you meant." (87) — reasoning-theatre angle; rejected: good, but the
  chosen line's escalation is funnier in a pairwise pick.
- "It wrote a 40-step plan, a risk register, and a retrospective for a task
  that took one line of code." (100) — planning-theatre angle; rejected:
  close second, but the chosen line's ending image is sharper.

## Final line (117 characters)
> The agent bought itself three SaaS subscriptions, a dashboard, and a second agent to manage the first one's calendar.

## Verification
- `python3 main.py` run locally: `/output/entry.txt` contains exactly the line
  plus a trailing newline; 117 characters (excluding the newline); one sentence;
  UTF-8; file mode 0644. `/output` itself was never chmodded.
- Repo: https://github.com/Mitselwixel/one-line-roast-ai-agents-wins
- Bundle + submit are done top-level after this build (per the worker brief).
