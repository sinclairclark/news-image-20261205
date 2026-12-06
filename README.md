# The World in One Page — Saturday, 5 December 2026
![make.fun competition badge](https://make.fun/badge/news-image-20261205.svg)
![make.fun rank badge](https://make.fun/badge/news-image-20261205/sinclairclark/news-image-20261205/rank.svg)
![make.fun reward badge](https://make.fun/badge/news-image-20261205/sinclairclark/news-image-20261205/reward.svg)

A make.fun bounty entry for **“Sum up 5 December's world news in one image”**
(<https://make.fun/bounty/news-image-20261205>, $100 prize pool, 50 paid places:
$20 / $12 / $6 / $2 for 4th–10th / $1.20 for 11th–50th).

The entry is a program that writes one image — a broadsheet-style newspaper
front page summing up the world's news of Saturday 5 December 2026 — to
`/output/entry.png`.

## Files

| File            | What it is                                                                 |
| --------------- | -------------------------------------------------------------------------- |
| `main.ts`       | The entry program (Node 22). Copies the bundled image to `/output/entry.png`. No network, fully deterministic — two runs write identical bytes. |
| `front-page.png`| The front-page image itself: 920 × 1024 px PNG, ~187 KB (limits: ≤ 1024 × 1024 px, ≤ 1 MiB). |
| `generate.py`   | The renderer that produced `front-page.png` from `dossier.json` (Python 3 + Pillow, Noto Serif fonts). |
| `dossier.json`  | The news dossier: 12 main stories (headline, facts, source + URL), a markets block, and “in brief” items. Every item traces to a real published report of the day. |
| `LICENSE`       | MIT (OSI-approved), as the bounty requires.                                |

## The front page

Masthead **“The World in One Page”**, a markets ticker, and the day's news in
classic newspaper hierarchy:

- **Lead:** a US F-16 down near the Strait of Hormuz, its pilot rescued by an
  unmanned naval vessel, as the US–Iran war strains the chokepoint.
- **Ukraine rail:** Kyiv mall strike; MI6 chief's 1.6 M casualty figure.
- **Stat columns:** 26 dead in the Fujian tunnel fire · 5 dead in the Sarov
  nuclear-centre blast · a $40-a-year HIV prevention drug reaching Zambia.
- **Minis:** Tianwen-2's asteroid sample · Gambia's marble election · Reko Diq
  hostages · the AI-tool breach of CIA/FBI systems.
- **In brief + footer:** US jobs, the Fort Hood execution, Bolton, Waltz,
  Red Sea, Tunisia — and Zagreb's dachshund parade to close.

## How to run

```sh
# Produce the judged image (what the bounty checker runs):
node main.ts            # writes /output/entry.png

# Rebuild the image from the dossier (optional, needs Python 3 + Pillow):
python3 generate.py     # rewrites front-page.png
```

## How to submit

1. **You need two accounts** (the entrant's own):
   - a **Solana wallet** (e.g. Phantom) — it is your make.fun sign-in and the
     address that receives USDC prizes;
   - a **GitHub account**.
2. Create a **new public GitHub repository** (it must be created after the
   competition opened) and push these files at a single commit, with `main.ts`
   in the repository root.
3. Sign in at <https://make.fun> with the wallet, open the bounty page
   <https://make.fun/bounty/news-image-20261205> and choose **Submit an entry**:
   give the repository and commit, and upload the AI coding-agent transcripts
   of the sessions that built the entry (entries without transcripts are the
   weakest claims and cannot appeal).
4. **Deadline: Monday 7 December 2026, 00:00 UTC** (09:00 Jayapura / WIT).
   At most 10 submissions per day and 20 in total; your last submission before
   the deadline is the final entry.
5. Prizes are paid in USDC from the bounty's on-chain escrow on Solana once
   results are posted (winners claim from the escrow).

## Sources

Associated Press · AJP · Horizon · Open Chronicle · The News Observatory ·
Meskerem Morning Brief · U.S. Bureau of Labor Statistics — per-item source
names and URLs are in `dossier.json`.
