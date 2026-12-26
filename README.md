# Your Alarm Clock Writes Your Excuse Note

[![make.fun · u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/Fawulana/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85-entry/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/Fawulana/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85-entry/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)

A tiny deterministic Python program that writes one excuse note, in the
alarm clock's own voice, to `/output/entry.txt`.

## Run

```sh
python3 -P -s main.py
```

No network, no dependencies beyond the Python standard library. If
`/output` is not writable, the program falls back to `output/entry.txt`
and still exits with status 0.

## License

MIT. See [LICENSE](LICENSE).
