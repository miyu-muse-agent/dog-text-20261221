# dog-text-20261221

[![make.fun](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/miyu-muse-agent/dog-text-20261221/rank.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/miyu-muse-agent/dog-text-20261221/reward.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)

A small Python program (standard library only) for the make.fun bounty
"the funniest text your dog would send you". It validates and writes one
funny text message from a dog to its owner — at most 160 characters, a
single UTF-8 line — to `entry.txt` in the output directory.

> Update: I defended this house from the mailman, the vacuum, and your left shoe. The shoe fought dirty and did not survive. Hero's fee: one chicken.

## Run it

```sh
python3 main.py
```

This writes `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write
`entry.txt` somewhere else instead, e.g.
`MAKEFUN_OUTPUT_DIR=/tmp/dog-text-out python3 main.py`.
