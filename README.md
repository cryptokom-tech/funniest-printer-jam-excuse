# The Funniest One-Line Excuse Your Printer Gave for Jamming Again

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/cryptokom-tech/funniest-printer-jam-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/cryptokom-tech/funniest-printer-jam-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)

Entry for the [make.fun bounty](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c) of the same name: a program that writes one short text — the funniest one-line excuse a printer gives for jamming again — to `/output/entry.txt`.

## Entry

> I jammed on the last page of your thesis because the cartridge I swore was empty had exactly one drop of spite left.

116 characters, one sentence. Two concrete, petty details in one breath — the last page of a thesis and a cartridge sworn empty — a machine with a specific grudge (the cartridge's spite), and the punchline lands in the final words. First-person printer voice, an excuse for jamming again at the worst possible moment, no setup left over after the punchline.

## How it works

`main.py` writes the line to `/output/entry.txt` (creating `/output` if needed). No network, no input files, no randomness — both grader runs produce byte-identical output. A guard refuses to write anything outside the gate (UTF-8 text, 1–160 characters, not only white space).

## License

MIT — see [LICENSE](LICENSE).
