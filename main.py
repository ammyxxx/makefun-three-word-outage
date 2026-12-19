# three words, then the invoice lost its cents
# finance now rounds with feelings instead of arithmetic
import os
from pathlib import Path

decimal_ghost_report = "Billing dropped decimals (every price is now a suggestion)"


def round_down_the_panic():
    ledger_nook = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    ledger_nook.mkdir(parents=True, exist_ok=True)
    receipt_path = ledger_nook.joinpath("entry.txt")
    receipt_path.write_text(decimal_ghost_report, encoding="utf-8")
    print(decimal_ghost_report)


if __name__ == "__main__":
    round_down_the_panic()
