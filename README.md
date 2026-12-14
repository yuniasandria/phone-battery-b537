# Phone Battery at 3%

[![make.fun](https://img.shields.io/badge/make.fun-bounty-000000)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

[Bounty page](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

One short line, 25 words or fewer, in the voice of a phone battery down
to its last 3% charge, summing up the choices that got it there.

## Run

```sh
python3 main.py
```

Writes the entry line as UTF-8 to `$ENTRY_OUT`, or to
`/output/entry.txt` when `ENTRY_OUT` is not set. Pure standard library,
deterministic: every run writes the same line.

## License

MIT. See [LICENSE](LICENSE).
