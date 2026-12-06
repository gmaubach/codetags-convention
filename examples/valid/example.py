# [MATURITY] !AB12CD@2026-12-03-1530 {STATUS=INPROGRESS} $ Beta, API may change
# [REVIEWED] !CD34EF@2026-12-04-0900 $ Code review of version 0.3 done
# [CREDIT] !AB12CD@2026-12-03-1531 $ Parsing approach based on PEP 350

# == [ CONVENTIONS ] ===================================
# Codetags: CONVENTION - Codetags 1.0.0
# <comment> [TAG] !<AUTHOR>@<YYYY-MM-DD-HHMM> {KEY=value} $ message

import csv


def read_rows(path: str) -> list[dict]:
    # [CONTINUE] !AB12CD@2026-12-03-1405 $ Add encoding detection, then tests
    with open(path, newline="", encoding="utf-8") as handle:
        # [CAVEAT] !AB12CD@2026-12-03-1406 $ DictReader treats the first row
        # + as header even if the file has none.
        return list(csv.DictReader(handle))


def retry(call, attempts: int = 3):
    # [TODO] !AB12CD@2026-12-03-1410 {ASSIGNEE=CD34EF; DUE=2026-12-31; PRIORITY=HIGH} $ Add backoff
    for _ in range(attempts):
        try:
            return call()
        # [HACK] !AB12CD@2026-12-03-1411 {TICKET=GH-17} $ Too broad, narrow down
        except Exception:
            pass


# [TODO] !AB12CD@2026-12-03-0905 {TZ=UTC} $ Align with the team in another zone
