# Invalid: WARNING and CRITICAL are reserved log level names (section 7).
# Correct: "# [CAVEAT] !AB12CD@2026-12-03-1620 $ Result depends on locale"
# Correct: "# [TODO] !AB12CD@2026-12-03-1621 {PRIORITY=SHOWSTOPPER} $ Fix data loss"

# [WARNING] !AB12CD@2026-12-03-1620 $ Result depends on locale
# [TODO] !AB12CD@2026-12-03-1621 {PRIORITY=CRITICAL} $ Fix data loss
rows = []
