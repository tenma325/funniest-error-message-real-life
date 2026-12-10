# Funniest Error Message for Real Life Wins

[![make.fun](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/tenma325/funniest-error-message-real-life/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/tenma325/funniest-error-message-real-life/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

This repository holds my entry for the make.fun bounty [Funniest Error Message for Real Life Wins](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b).

The bounty asks for the funniest single-sentence error message for an everyday human problem, complete with a realistic error code, in at most 25 words. Mine reports the crash everyone hits weekly — motivation failing to load on a Monday morning — as ERROR 404-MOTIVATION_NOT_FOUND, with honest recovery steps: restart tomorrow, or clear the weekend cache and try again.

## How the program works

```bash
python3 main.py
```

The script verifies the error code's plausible shape, counts the words against the 25-word ceiling, and confirms the Monday setting and restart advice survive. Only then does it write the message, plus a trailing newline, to `/output/entry.txt` and print it.

## License

MIT — see `LICENSE`.
