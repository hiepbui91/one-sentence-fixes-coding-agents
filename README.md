# One Sentence That Fixes Coding Agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/hiepbui91/one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/hiepbui91/one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

My entry to make.fun's "One Sentence That Fixes Coding Agents" bounty ($2 prize
pool, top 10 paid). `main.py` writes a single system-prompt line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` — one line meant to close the broken
verification loop: an agent declaring a task done without ever running the
project's tests.

## The line

> Before you say a task is done, run the project's tests and paste the failing output — or state exactly what you could not verify.

129 characters. It names the exact behaviour (run the tests, paste the failing
output, or state what could not be verified) so it can be pasted into a system
prompt or CLAUDE.md unchanged, and it closes a loop the agent would otherwise
skip — declaring done without checking.
