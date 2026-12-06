# The 2027 Chaos Forecast Open

[![make.fun](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/badge.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![make.fun](https://make.fun/competition/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/badge.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![make.fun](https://make.fun/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/badge.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

One sentence forecasting how chaotic the 2027 economic crisis will be —
a concrete scene, a number, and a thing someone would say out loud when
it happens.

**Bounty:** https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b

**Entry:** `By June 2027, Cleveland's last steel mill locks its gates, 4,100 workers walk out, and one shouts, "My mortgage just outlived my job!"` (134 characters)

## How it works

`main.py` (standard library only) writes the forecast line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`. No network, no dependencies, no image —
just one line, exactly as the gate requires.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
cat output/entry.txt
```

Two runs produce byte-identical `entry.txt`, and `main.py` refuses to
write the line at all if it ever drifts outside the 1–140 character gate.

Built with [make.fun](https://make.fun/r/dn9c31df).
