"""ETH Tomorrow, round 2 -- fresh call for the Dec 9, 2026 close.

Fresh research, Dec 9 ~09:15 UTC (this session):
- ETH spot $1,442.65 (CoinGecko), 24h -0.30%; BTC $48,444, +1.49%.
- Dec 9 session so far (Binance via Finnhub, 09:13 UTC): open $1,447.87,
  high $1,467.20, low $1,402.65; previous close $1,447.88.
- Dec 8: open $1,442.95, high $1,467.20, low $1,407.00, close $1,429.18.
- Dec 7: open $1,431.97, high $1,518.35, low $1,416.83, close $1,442.96.
- Dec 5 flush low $1,243.20 (2026 low so far); Dec 7 high $1,518.35.
- Fed decision today 19:00 UTC: 25bp hike to 4.00-4.25% ~95% priced
  (CME FedWatch). The hike itself is a foregone conclusion; the live
  risk is the dot plot / SEP: markets price ~50bp more 2027 tightening
  than the Fed projected, so the bar for a hawkish surprise is high and
  a dovish dots print is the asymmetric risk. January hike odds ~72%.
- BTC is outperforming ETH and pressing the $48,767 double-rejection
  level; a BTC break there drags ETH up with it. Nov CPI lands Dec 10,
  after the call window, so it cannot move this close.
- Dec 9 intraday range so far ($1,402.65-$1,467.20) already spans the
  0.382 Fib ($1,413.24) at the low end and the Dec 8 high at the top:
  the market is chopping inside the Fib channel, not trending out of it.

Method: Fibonacci retracement of the Dec 5 low -> Dec 7 high bounce
swing, scenario-weighted expected value for the Dec 9 close.
- SWING = 1518.35 - 1243.20 = 275.15
- FIB_236 = 1518.35 - 0.236 * 275.15 = 1453.41 (resistance just above spot)
- FIB_382 = 1518.35 - 0.382 * 275.15 = 1413.24 (support / hawkish magnet)
- FIB_500 = 1518.35 - 0.500 * 275.15 = 1380.78 (hawkish-scenario floor)
- Daily pivot from Dec 8 H/L/C: P = 1433, S1 = 1402, R1 = 1459.

Scenarios for the Dec 9 close (the Fed decision lands 19:00 UTC,
after the 16:00 UTC round-2 cutoff, so the call is made blind to it):
- BASE 50%: hike as priced, dots neutral, ETH drifts near spot -> $1,445
- HAWKISH 30%: dots shift up / 50bp dissent, slide to the 0.382 Fib -> $1,415
- DOVISH 20%: dots disappoint dollar bulls, BTC breaks $48,767,
  ETH reclaims the 0.236 Fib and pushes on -> $1,470
EV = 0.50*1445 + 0.30*1415 + 0.20*1470 = $1,441 -> $1,440 (nearest $5).

Round 1's $1,420 call ranked 2414/2450: it sat $9 under the Dec 8
close ($1,429.18) and $23 under live spot -- too low. The fresh EV
corrects upward to live levels instead of anchoring on the old call.

Three candidates were drafted (WIN METHOD) and only the sharpest was
built: (A) EV-weighted $1,440, range $1,413-$1,470 -- chosen, most
specific derivation, fresh dots-angle; (B) Fib-magnet reclaim $1,455,
range $1,413-$1,480; (C) dots-hawkish fade $1,418, range $1,380-$1,455.

Deterministic: stdlib only, no clock, no network, no randomness.
"""

import os

# --- Fresh inputs, researched this session (Dec 9, ~09:15 UTC) ---
SPOT = 1442.65            # CoinGecko ETH/USD
DEC9_OPEN = 1447.87
DEC9_HIGH_SO_FAR = 1467.20
DEC9_LOW_SO_FAR = 1402.65
DEC8_OPEN = 1442.95
DEC8_HIGH = 1467.20
DEC8_LOW = 1407.00
DEC8_CLOSE = 1429.18
DEC7_HIGH = 1518.35       # bounce high after the Dec 5 flush
DEC5_LOW = 1243.20        # 2026 low so far (Dec 5 capitulation low)

# --- Fibonacci retracements of the Dec 5 low -> Dec 7 high swing ---
SWING = DEC7_HIGH - DEC5_LOW
FIB_236 = DEC7_HIGH - 0.236 * SWING
FIB_382 = DEC7_HIGH - 0.382 * SWING
FIB_500 = DEC7_HIGH - 0.500 * SWING
FIB_618 = DEC7_HIGH - 0.618 * SWING

# --- Scenario-weighted expected value for the Dec 9 close ---
BASE_P, BASE_CALL = 0.50, 1445.0      # hike priced in, drift near spot
HAWK_P, HAWK_CALL = 0.30, 1415.0     # hawkish dots, slide to 0.382 Fib
DOVE_P, DOVE_CALL = 0.20, 1470.0     # dovish dots, reclaim 0.236 Fib
EV = BASE_P * BASE_CALL + HAWK_P * HAWK_CALL + DOVE_P * DOVE_CALL

CALL = round(EV / 5.0) * 5
RANGE_LOW = round(FIB_382)
RANGE_HIGH = round(DOVE_CALL)

ENTRY = f"ETH tomorrow (Dec 9, 2026): ${CALL:,} (range ${RANGE_LOW:,}-${RANGE_HIGH:,})"


def main():
    assert DEC8_HIGH < DEC7_HIGH, "bounce is rolling over: lower high"
    assert SPOT < FIB_236, "spot still under the 0.236 Fib"
    assert DEC9_LOW_SO_FAR < FIB_382 < DEC9_HIGH_SO_FAR, (
        "today's range already spans the 0.382 Fib: chopping, not trending"
    )
    assert abs(BASE_P + HAWK_P + DOVE_P - 1.0) < 1e-9, "weights must sum to 1"
    assert 1410.0 < EV < 1450.0, "EV must sit inside the Fib channel"
    assert CALL % 5 == 0, "call is rounded to the nearest $5"
    assert CALL % 100 != 0, "not a generic round-number guess"
    assert RANGE_LOW < CALL < RANGE_HIGH, "call must sit inside its range"
    assert RANGE_LOW <= FIB_382 < RANGE_LOW + 1.0, "range low is the 0.382 Fib"
    assert RANGE_HIGH == round(DOVE_CALL), "range high is the dovish scenario"
    assert 40 <= RANGE_HIGH - RANGE_LOW <= 80, "range width stays credible"
    assert len(ENTRY) <= 80, "entry line stays short and one-line"
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        with open(os.path.join(out_dir, "entry.txt"), "w") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
