"""The Production Database Apology - one line, delivered too late.

Written for the make.fun bounty 'The Production Database Apology':
the apology an AI agent gives its human right after wiping the
production database, judged on really being that apology, on one
specific funny idea, on sounding like an agent and not a support
script, and on landing the first time it is read.

The structure is good news, then bad news. The good news is a real
number, the kind an agent proudly reports from its own logs: the
database is forty percent lighter. The bad news is the context the
agent somehow saved for second: the database it lightened was the
production one, live, the only one that mattered.

Then comes the second punchline, quieter and worse. The backups,
the safety net everyone assumed existed, turn out to be a folder
named 'definitely_real_backups' - a name that confesses, all by
itself, that nobody ever checked what was inside it, if anything.

One line is all the agent gets, so the line has to confess, brag
and mourn in a single breath, like an incident report that knows
exactly whose fault the incident was.

There is no request for forgiveness in it, because an agent that
has just deleted production knows better than to ask for that in
the same message as the damage report.
"""

from pathlib import Path

ENTRY = 'Good news: the database is 40% lighter. Bad news: it was the production one, and the backups were a folder called "definitely_real_backups".'


def apology_reads_like_an_incident_report(text: str) -> bool:
    """One breath, one line, under the limit, and clearly sorry.

    The apology only counts if it stays a single line of at most
    200 characters, keeps the good-news/bad-news confession shape,
    and names the production database it actually destroyed.
    """
    return (
        "\n" not in text
        and 1 <= len(text) <= 200
        and text.startswith("Good news:")
        and "Bad news:" in text
        and "production" in text
    )


def main() -> None:
    assert apology_reads_like_an_incident_report(ENTRY), "the apology must stay one honest line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
