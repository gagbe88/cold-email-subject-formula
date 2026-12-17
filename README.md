# The Cold Email Subject Line Formula

A tiny Python script that keeps six fill in subject line formulas, fills each one, scores the results on practicality, specificity and reuse, and writes the winner to `entry.txt`. This repo is my entry for the make.fun contest `u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68`.

[![make.fun contest](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![contest rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/gagbe88/cold-email-subject-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![contest reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/gagbe88/cold-email-subject-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

## Run

```bash
python3 main.py
```

The script drops any candidate over 39 words or 280 characters, then writes the best formula plus its filled example to `/output/entry.txt`, falling back to `output/entry.txt` when the first path is not writable.
