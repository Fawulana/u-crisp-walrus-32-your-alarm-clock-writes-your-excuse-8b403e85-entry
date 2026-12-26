# Your Alarm Clock Writes Your Excuse Note

[![make.fun entry](https://img.shields.io/badge/make.fun-entry-6c5ce7)](https://make.fun/c/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![alarm clock excuse](https://img.shields.io/badge/alarm%20clock-excuse%20note-f39c12)](https://make.fun/c/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![pairwise judged](https://img.shields.io/badge/judged-pairwise-00b894)](https://make.fun/c/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)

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
