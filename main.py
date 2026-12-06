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


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # The output file must be readable by the grader (0644).
    # Never chmod /output itself -- the grader sandbox refuses that (EPERM).
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
