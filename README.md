# Friday 5 PM Hotfix: the sharpest one-line commit message

[![make.fun bounty](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![make.fun rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/abdulkemal76-tech/makefun-friday-hotfix/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![make.fun reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/abdulkemal76-tech/makefun-friday-hotfix/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

A small program that writes exactly one line: the git commit message for a
Friday 5 PM production hotfix.

## The line

```
fix(checkout): broke at 5pm Friday, fixed at 5:04
```

It names what broke (checkout) and that it is fixed, in as few hard words
as possible. The humour comes from the hour itself: the whole Friday 5 PM
disaster lasted four minutes. The fix was calm; the hour was the disaster.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Python 3.13, standard library only. No dependencies, no network.
