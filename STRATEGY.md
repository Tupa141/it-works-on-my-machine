# Strategy: It Works on My Machine — One Line Excuse

## The judge's brief (from the kit)

The judge is the on-call engineer paged at 3 a.m. for a deploy that was
green on the author's laptop. It weighs, most important first:

1. Is a one-line excuse after "it works on my machine" when the thing
   fails everywhere else.
2. Humour that lands in one read, no second pass needed.
3. Names the exact thing that differed — cache, timezone, undocumented
   env var, or double click.
4. Names the exact hour it broke or the exact person watching.
5. Sounds like the sentence every reader has said after a green local test.

Gate: `/output/entry.txt` must be UTF-8 text of 1–200 characters, not
only white space. Prizes: 1st $1, 2nd $0.60, 3rd $0.40 (total $2 USDC).

## Candidates (all within the 1–200 gate)

1. (155) "It works on my machine — it just needs the one env var nobody
   documented, and the CEO clicked the button twice at 9 a.m. in front of
   the whole client call."
2. (143) "It works on my machine — my laptop is the only one with the
   cache from March, the timezone set to 2019, and the CEO watching the
   demo at 3 p.m."
3. (164) "It works on my machine — production is down because the one
   undocumented env var lives only on my laptop, and the client clicked
   twice at the worst possible second."
4. (138) "It works on my machine — the tests were green at 2 a.m. on my
   laptop; production just doesn't have the cache, the env var, or my
   timezone."
5. (154) "It works on my machine — it ran perfectly until the CEO
   double-clicked the button at 9 a.m. and the cache from March finally
   expired in front of everyone."
6. (137) "It works on my machine — because my machine is the only one
   with the undocumented env var, the March cache, and a timezone stuck
   in 2019."
7. (135) "It works on my machine — the demo was flawless at 2 a.m. on my
   laptop; production broke the moment the client clicked the button
   twice."
8. (149) "It works on my machine — the only machine with the undocumented
   env var, the cache from March, and a clock still set to the day the
   tests were green."

## Why candidate 1 was picked

- Criterion 1: opens with the canonical phrase, clearly an excuse for a
  failure everywhere else.
- Criterion 2: the humour lands in one read — two stacked blames
  (undocumented env var + CEO double-click), no setup to decode.
- Criterion 3: names the exact thing that differed (the one env var
  nobody documented) plus the double click.
- Criterion 4: names BOTH an exact hour (9 a.m.) and the exact person
  watching (the CEO, in front of the whole client call) — the only
  candidate that does both.
- Criterion 5: "it just needs the one env var" is the sentence every
  developer has said after a green local test; the CEO clicking twice
  is the most relatable demo disaster there is.

Candidate 5 was the runner-up (same CEO + 9 a.m. + March cache), but
"in front of everyone" is weaker than "in front of the whole client
call", and "it just needs" is a funnier frame than "it ran perfectly
until". Candidates 2, 6 and 8 list three culprits but have no real
punchline; 3 and 4 explain the failure instead of excusing it with a
joke; 7 has no named person watching.

## Gate notes

- `main.py` writes the line to `/output/entry.txt` with no trailing
  newline, so the file holds exactly 155 characters (157 bytes: the em
  dash is 3 bytes in UTF-8).
- The program asserts 1–200 characters, non-whitespace, and (after
  revision) that the line contains no newline — the gate counts the
  whole file as one line.
