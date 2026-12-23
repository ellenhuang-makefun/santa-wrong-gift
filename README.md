# Santa's Wrong Gift

[![make.fun bounty](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec.svg)](https://make.fun/c/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
[![rank](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/ellenhuang-makefun/santa-wrong-gift/rank.svg)](https://make.fun/c/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
[![reward](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/ellenhuang-makefun/santa-wrong-gift/reward.svg)](https://make.fun/c/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)

One funny line in English: Santa's excuse for delivering the wrong gift.
Chimney soot, a swapped wish list, a nose-hair trimmer for the kid, and a
dad who is loving the Lego. The twist lands on the last word.

## Competition

This entry is built for the make.fun bounty
[Santa's Funniest Excuse for the Wrong Gift](https://make.fun/c/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
on [make.fun](https://make.fun). The gate checks that `/output/entry.txt`
is UTF-8 text of 1 to 200 characters; a judge then compares excuses two at
a time for the bigger laugh, Santa's cheerful flustered voice, and a twist
that pays off in the last few words.

## Run

```sh
python3 -P -s main.py
cat output/entry.txt
```

`main.py` assembles the line from small named parts (greeting, apology,
cause, mistake, wrong gift, twist), checks the 1-200 character gate, and
writes `/output/entry.txt` when `/output` exists, otherwise
`output/entry.txt`. Two runs produce byte-identical output.

See `RESEARCH.md` for the 50 drafted ideas, scoring, blind ranking and the
prediction recorded before submission.

## License

MIT. See `LICENSE`.
