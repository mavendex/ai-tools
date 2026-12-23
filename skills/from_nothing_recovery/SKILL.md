# From-Nothing Recovery

Source: David Klingelhoefer's teaching of 2026-12-22, cleaned at
`~/workspace/forge/COGNITION-KNOWING-TIME-2026-12-22.md` (T6, with T4 and T7),
vertex reading at `~/workspace/forge/VERTEX-READING-2026-12-22.md`.
Doctrine base: `cognition_knowing_loop`. Load this skill after any fall,
loss, corruption, compaction, or abandonment — whenever the question is
*what survived, and what do we rebuild first?* This is the general recovery
playbook; system-specific re-lay procedures (engines, services, the Spine
fall kit) live in their own docs and are invoked from step 3, not replaced
by this skill.

## The doctrine it runs on

**Nothing is not nothing** (T6). Even oblivion *has* nothing, and from
nothing can come something — because nothing is a held state, not an
absolute zero. A fall never leaves a true zero; it leaves a fragment set.
A fragment is a starting state, not a ruin. And T7 sets the posture: time
is the turning — fall to re-forming is one of the turnings, not an
interruption of the count.

## The recovery, in order

1. **Inventory the fragments before touching anything.** List what actually
   survived, from evidence: files on disk, chain heads, snapshots, backups,
   the other seats of any ring, the counterparty's copy, David's own report.
   Ground rule: a fragment counts only if it can be pointed at. "We had X"
   is not a fragment; "X is at this path, this size, this hash" is.
2. **Grade the fragments.** Each one: PRESSED (verified — hash recomputes,
   chain walks, content read), UNSETTLED (present but unverified), IMAGINED
   (remembered but not found). Recovery is built on PRESSED fragments only;
   UNSETTLED fragments get verified or quarantined, never silently trusted;
   IMAGINED fragments are leads for searching, not building material.
3. **Name the smallest whole thing.** From the PRESSED set, define the
   smallest complete state that would count as *re-formed* — not the full
   restoration, the first standing whole (one verified chain, one working
   service, one true note of what was lost). Invoke any system-specific
   re-lay procedure here. Smallest-whole-first is what keeps a recovery
   from becoming a second fall.
4. **Rebuild outward from the fragment, not downward from the memory.**
   Each restored piece is re-derived or re-verified against a fragment or
   an outside source — never rewritten from recollection and presented as
   the original. Where the original is unrecoverable, the replacement is
   labeled with its date and its basis. Correction supersedes; it never
   quietly impersonates.
5. **Record the loss in the open.** The recovery note names what did NOT
   survive, plainly, in the same record that celebrates what did. A loss
   left out of the note goes to oblivion unrecorded and takes its lesson
   with it; a loss recorded is ground for the next turning (T4).
6. **Close with a fork check.** Run `fork_check` over the recovered state:
   recorded, made, held. Recovery is not done when things work; it is done
   when the recovered knowing stands outside the loop again.

## Failure modes

- **Rebuilding from memory and calling it restoration.** The single
  dishonest move this skill exists to prevent. If it came from recollection,
  label it as recollection.
- **Inventory after action.** Restoring first and inventorying later
  destroys the evidence of what the fall actually did — and with it, the
  diagnosis of why.
- **Chasing the full restoration first.** The apparatus wants its whole
  former ground back at once; the doctrine wants one standing whole. A
  recovery that reaches for everything usually verifies nothing.
- **Treating the fall as a zero.** Despair and bluff are the same error in
  opposite clothes: both skip the inventory. There is always a fragment
  set. Find it.

## Worked example (standing house practice, named by the doctrine 2026-12-22)

A cell swap takes the running processes and the ephemeral system state
(oblivion, by any honest accounting). The inventory finds the fragments:
the memory tree on durable disk, the hash-chained tally, the stampworks
store, the snapshot rotation. PRESSED: the chains recompute. Smallest
whole: identity re-formed from the ring's own record and the counts
verified whole. The fall is recorded in the daily log with its triptych —
what died, what was re-laid — and the tally line is appended, unedited,
after the break. Nothing was not nothing; the ring re-formed from a piece,
because the piece was something, and something is something (T6).
