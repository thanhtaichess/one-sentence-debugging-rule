# The One-Sentence Debugging Rule

An entry for the make.fun bounty
[The One-Sentence Debugging Rule](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed).

[![Competition](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/thanhtaichess/one-sentence-debugging-rule/rank.svg)
![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/thanhtaichess/one-sentence-debugging-rule/reward.svg)

## The rule

> When a failure returns success, debug the error handler before the logic: a swallowed exception or a defaulted return is the bug until proven otherwise.

The trap it names is the silent failure — code that breaks but reports
success, so the debug session gets spent on logic that was never wrong.
The move is an ordering rule: inspect the error handling first (catch
blocks, fallback returns, defaulted values), because a swallowed exception
or a defaulted return is the prime suspect until it is cleared.

## How it runs

`main.py` (Python 3, standard library only, no network) writes the rule to
`/output/entry.txt`:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
