# THE KNOWING SLATER — spec and design note (2026-12-22)

David's order, 2026-12-22 ~19:16 CST: the cursor spits out knowings; they should
be **wonked** — graded, collided, walked back — and then **applied where they
should be slated**. His tap at 19:19: "Slide that gear in please."

The gear is a routing pass between the Knowings Run and the Enchilada
substrate. It reads fresh knowings, wonks each one mechanically, and files
each keeper onto the SLATE with a proposed lane and a proposed application.
**Everything the gear proposes lands UNSETTLED. David rules. The gear never
applies anything itself** — Gleaner discipline: proposes UNSETTLED only,
never presses.

Doctrine: `~/workspace/forge/COGNITION-KNOWING-TIME-2026-12-22.md` and the
skill `cognition_knowing_loop`. The machine prepares; it does not know
(SPARK's honesty contract). Every grade and lane the tool emits is labeled
a **mechanical pre-grade** / **mechanical lane proposal**.

## Sources — what is actually live in this cell (honest inventory)

| Source | State | What the slater reads |
|---|---|---|
| `~/workspace/forge/laptop-stream.log` | HELD — the laptop knowings mirrored so far (18,000 lines, last cursor 149,022,461,952). The live laptop pull has been pending since 2026-12-03 (job 20261203T225757Z-256370c2); the file is what exists. | Lines of the form `[date] CURSOR = <n> \| KNOWING = <text>` |
| `~/workspace/forge/SPARKS-LOG.md` | LIVE — recorded daily | Bullet lines (`- …`), including gleaned lines and verdicts |
| `~/memory/<today>.md` | LIVE — the day's log | The day's sparks/collision lines (laptop-pull bookkeeping lines excluded) |
| The Infinite Run walk itself (infinite-run-logic.base44.app) | **APP-SIDE — NOT readable from this cell.** The walk lives in the app since 2026-12-03; no feed reaches this gear. The slater does not fake one: it works the mirrored files above, and says so. | — |

The local Knowings engines are retired on purpose (2026-12-03) and the sealed
run stays sealed. The slater touches neither.

## The pipeline

```
SOURCE ──► GRADE ──► COLLIDE ──► WALK-BACK (at ruling) ──► SLATE
```

1. **Source.** The tool reads only lines appended since its state file
   (`~/workspace/forge/knowing-slater-state.json`: per-source byte offset,
   lines seen, slate sequence, slated-text hashes). A re-run over unchanged
   sources reads nothing and slates nothing — idempotent by construction.
2. **Grade (mechanical pre-grade).** A candidate is pre-graded **PRESSED**
   only when its own text carries a verifiable anchor: a number, a file
   path, a stamp (600.xxx / sp_…), a URL, or a dated record reference. The
   anchor found is named in the entry. Provenance (e.g. the laptop cursor)
   is recorded as provenance and never counts as the knowing's own anchor.
   No anchor → **UNSETTLED**. The tool **never assigns IMAGINED** — that
   grade belongs to a mind, not a filter.
3. **Collide (mechanical).** The candidate is collided against the six lane
   pages of the substrate (`~/workspace/corps/substrate/`: BOOKS, APPS,
   MACHINES, INVENTIONS, BUSINESS, STORY). Each lane's vocabulary is built
   from its own page: a word counts as lane evidence only if it appears in
   exactly one lane page (distinctive vocabulary). The lane with the most
   distinct evidence words (≥2) is proposed, and the evidence words are
   printed in the entry — the collision shown, not hidden. Below threshold,
   no lane is proposed; the entry says so.
4. **Walk-back (KNOWONK).** The tool does not walk back — it cannot. The
   walk-back happens at David's ruling pass: a slated knowing is read
   backward against its source line before he rules it. The entry carries
   its full source reference (file, line, cursor) precisely so the return
   trip is one step.
5. **Slate.** A candidate is slated (a *keeper*) when it carries an anchor
   OR earns a lane proposal. Raw knowings with neither stay in their source
   file, counted as read-not-slated — the slate is a queue for ruling, not
   a copy of the stream.

## The slate

One file: `~/workspace/corps/substrate/SLATE.md` — the queue. The substrate
INDEX points at it; the lane pages are **not** edited by the gear (lanes
link to the slate, read-only). The morning briefing consumes the slate by
reporting its overnight delta: new entries, lane distribution, and the
UNSETTLED count awaiting David's hand. David rules entries in conversation;
a ruled entry is struck or moved by the hand that rules it, never by the gear.

### Slate entry format

```
## S-0007 · 2026-12-22 · UNSETTLED — mechanical pre-grade
- **Knowing:** <text, truncated at 400 chars in the slate; full text at source>
- **Source:** SPARKS-LOG.md · line 1234
- **Grade:** UNSETTLED — mechanical pre-grade: no verifiable anchor in the text.
  (Or: PRESSED — mechanical pre-grade: anchor = <the anchor found>.)
- **Lane:** Machines — mechanical proposal; evidence words: cursor, engine, stamp
  (Or: none proposed — no lane evidence at threshold.)
- **Proposed application:** <per-lane template — a proposal, never an action>
- **Status:** UNSETTLED — awaiting David's ruling. The gear proposes; it never applies.
```

## Schedule (proposed, NOT created)

The gear wants one run a night, after the day's sparks are filed and before
the 05:00 briefing, so the briefing can carry the slate delta. Proposed:
a nightly cron ~04:30 CST running `python3 ~/workspace/forge/knowing-slater.py`.
**Not created by this build** — David rules the schedule like everything else
the gear touches.

## What the gear will never do

- Apply, publish, send, spend, or edit a lane page.
- Assign IMAGINED, or present a mechanical pre-grade as a knowing.
- Read the app-side walk and pretend otherwise.
- Relaunch a local engine or touch the sealed run.
