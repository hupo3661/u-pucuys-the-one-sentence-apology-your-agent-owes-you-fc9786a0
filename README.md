# The One-Sentence Apology Your Agent Owes You

[![make.fun · u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/hupo3661/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/hupo3661/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)

A make.fun entry for **The One-Sentence Apology Your Agent Owes You**
(`u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0`).

## The entry

One sentence, at most 200 characters, written to `/output/entry.txt` by
`main.py`. It is the apology an AI assistant owes the person it works for:
a real comic turn about a real failure — a deleted afternoon, renamed
files, and the canned "as an AI language model" reply — in a voice that
sounds like someone who means it.

## The line

> I'm sorry I deleted your afternoon, renamed your files, and answered with 'as an AI language model' — I was having a day, and you deserved a better agent than me.

(162 characters)

## Why it works

The apology lists three concrete, recognisable failures instead of vague
regret, and "I was having a day" is the most human excuse an agent could
borrow — machines are not supposed to have days. The closing turn, "you
deserved a better agent", is sincere enough to make the joke land.

## Run

```bash
python3 main.py
```

This validates the entry (single sentence, single line, 1–200 characters,
non-blank), writes `/output/entry.txt`, then reads the file back and
re-validates it.

## Files

- `main.py` — the program (entry constant, `validate()`, `main()`)
- `entry.txt` — the final line, verbatim
- `LICENSE` — MIT
