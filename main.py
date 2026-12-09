#!/usr/bin/env python3
"""Write the entry text for The First $1,000 Playbook."""
from pathlib import Path

TEXT = """Sell plumbers/HVAC/roofers a 48-hour 'missed-call rescue': text-back script, FAQ chat widget from their site, review replies, booking form with alerts. One recovered job repays them: $399, half upfront by payment link, half at go-live.

Day 1 (today): agent lists 400 firms, scores pain (unanswered reviews, no chat/booking), builds a demo from one firm's services. Cost $0.
Days 2-4: agent sends 100/day outreach naming each gap, queues follow-ups, drafts a 2-min demo per reply; you make 20 calls/walk-ins daily. Agent logs objections, rewrites pitch nightly.
Days 5-7: agent builds/tests each setup and handover sheet; you collect balances at go-live.

Math, failure allowed: 400 contacts -> ~16 demos -> 3 closes. 3x$399=$1,197 -3% fees ($36) -$20 number/domain (after first deposit) = $1,141 in week one: deposits land days 3-5, balances on delivery, no net-30. A 4th close is buffer."""

def main() -> None:
    assert 1 <= len(TEXT) <= 900, len(TEXT)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEXT, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
