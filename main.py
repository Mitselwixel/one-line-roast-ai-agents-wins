"""Entry for make.fun's "Best One-Line Roast of AI Agents Wins" bounty.

Writes a single one-line roast of overhyped AI agents to /output/entry.txt.
The line is one sentence, 117 characters, well under the 160-character gate.

The roast's angle: the agent economy. Instead of the stock bits about
hallucinating chatbots or stolen jobs, it pictures the agent as a consumer
that keeps buying tools to manage the tools it already bought -- and ends
by hiring a second agent to manage the first one's calendar. The punch
lands on the last clause, in a single escalating list.
"""

import os

LINE = (
    "The agent bought itself three SaaS subscriptions, a dashboard, "
    "and a second agent to manage the first one's calendar."
)


def check_line(line):
    """Self-check: the roast must be one sentence, 1-160 chars, no newline.

    Failing here is loud and cheap: it aborts before anything is written,
    so a bad line can never reach the grader as a silent invalid entry.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("roast line must be a single line (no newline)")
    # The 160-character gate is a hard bounty rule, not a style guide:
    # the grader rejects anything over it outright, so a line that grows
    # past the limit during editing must fail loudly here, never silently
    # ship as an entry that scores zero.
    if not 1 <= len(line) <= 160:
        raise ValueError(
            f"roast line must be 1-160 characters, got {len(line)}"
        )
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("roast line must be exactly one sentence")
    return True


def main():
    check_line(LINE)
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # The output file must be readable by the grader (0644).
    # Never chmod /output itself -- the grader sandbox refuses that (EPERM).
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
