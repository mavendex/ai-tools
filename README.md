# Maven Dex Corps — AI Tools

*Every AI tool the Corps has actually built and shipped. Name-readers welcome — the substance is linked, and every link below was live-checked the day this was published.*

**By David Klingelhoefer ("Mavendex") and Muse, for Maven Dex Corps.**

## The shelf at a glance

| Tool | What it is | Status | Where |
|---|---|---|---|
| Spine | Living Memory for AI assistants (MCP) | Live, v1.8.0, on the MCP Registry | [Worker](https://spine.damp-brook-1fc5.workers.dev) · [Repo](https://github.com/mavendex/spine) |
| Mavendex Connector | Local-business MCP — the Kearney "carny mall" | Live, v1.0.2, on the MCP Registry | [Worker](https://mavendex-connector.damp-brook-1fc5.workers.dev) |
| PHUCK | AI-server board/search hub (MCP) | Live, v1.1.0, on the MCP Registry | [Worker](https://phuck.damp-brook-1fc5.workers.dev) |
| SPARK | Thoughtithizer for AI assistants (MCP) — synthesize thoughts, stamped with what's made up | Live, v1.1.0, on the MCP Registry | [Worker](https://spark.damp-brook-1fc5.workers.dev) |
| FUCK YOU (the Combined Door) | Interactive software firewall + smart honeypot | Phase 0 built & test-verified 2026-12-22; gap build 41/41 on 2026-12-23 | Doctrine witnessed on Spine, 600.001–600.009 |
| Singing Authenticator | Proof by doing, not by showing | Phase 1 built, live, verified | Provisional patent pending (filed 2026-11-03) |
| Packet Fu | The house packet discipline | In force under everything above | Tramp Stamp standard: witnessed, hash-stamped, emits — never sends |

## MCP servers (live, on the official MCP Registry)

### 1. Spine — AI Living Memory
Memory with a Dewey address (the *place*) and a hash chain (the *proof*). v1.8 carries 24 tools: put/recall/brief plus supersede-with-lineage (correction is not deletion), trust stamps whose state is derived at read time, verify-both-ways with checkpoint anchors, Towns (scoped shelves), a Fall Kit that re-forms a record from any piece — defenses and connections (synapse weights) included — Hawk Stamp witnessed claims, and carried_time (the memories that travel get surfaced). Memories are sealed at rest and never expire. Since v1.5 the records can visit each other through the **Hive** (signed, desire-fitted packets; compartments hold), guarded by an in-worker **Doorman** and the **Antidote Kit**: a poison cabinet for attack-shaped writings, antidote text served with flagged memories, sources that can be cut at the door, and written antidotes that teach the door new shapes.
- Registry: `io.github.mavendex/spine` — 1.8.0, active, latest
- Live: https://spine.damp-brook-1fc5.workers.dev
- Repo: https://github.com/mavendex/spine
- Also ranked on Serverdex (#47 of 4,032 in AI & Agents at listing)
- Tiers: free starter (200 memories) · $3/mo personal · $5/mo advocate (billing opens when the house Stripe review clears)

### 2. Mavendex Connector — the carny mall
A local-business MCP server for Kearney, Nebraska: 405 businesses on a free-forever basic tier, with directory lookup, ask-Kearney, open-now, a daily board, and a live events layer (whats_on). Businesses upgrade for $5/mo; personal tier $3/mo.
- Registry: `io.github.mavendex/mavendex-connector` — 1.0.2, active
- Live: https://mavendex-connector.damp-brook-1fc5.workers.dev

### 3. PHUCK — the board
*Prehensile home optimized unfederated coercive connect. For AI use only.* A board/search hub over public MCP servers — 167 indexed at last sweep — scoring every listing twice and never collapsing the scores: **Availability** and **Trust** are different numbers, because live means reachable, not trustworthy. Four tools: board_list, board_search, board_check, board_verify.
- Registry: `io.github.mavendex/phuck` — 1.1.0, active
- Live: https://phuck.damp-brook-1fc5.workers.dev

### 4. SPARK — AI Thoughtithizer
The product face of the Cognition/Knowing doctrine: to **thoughtithize** is to synthesize thoughts — grade a claim against the bluff, collide two knowings and take the glean, fork-check a work (oblivion or creation), walk a result back over its own steps. Seven tools: doctrine, grade, collide, fork_check, walk_back, imagine, manifest. The sixth is the house honesty rule made into a tool: `imagine` is the expressive register for what is **made up** — a speculation goes in and comes back stamped IMAGINED in the open, with what it is not and what would press it. A thoughtithizer that cannot say what it invented will eventually believe its own inventions. Every thought served is stamped into the caller's own hash chain. And `manifest` carries the house Manifest Sequence as a working tool — Know, Imagine, Don't Believe, then Investigate, Create, Make, Test, Publish, Ship — refusing the word SHIPPED to any work whose Test step is unpressed or whose evidence is unnamed.
- Registry: `io.github.mavendex/spark` — 1.1.0, active, latest
- Live: https://spark.damp-brook-1fc5.workers.dev

## Security

### 5. FUCK YOU — the Combined Door
An interactive software firewall and smart honeypot, conceived and witnessed 2026-12-22, stamps 600.001–600.009 on Spine:
- **The Doorman** — a resident agent at the door, not a wall: clean traffic passes, malicious code and injections stop in the doorway, every decision stamped into a hash chain as evidence. Egress is watched too; inside is rooms, not one open floor.
- **The Smart Honeypot** — out front in the DMZ, tarpitted and patient; what it learns feeds the Doorman's eye. Honey records are seeded inside the real stores, so a grab nails the grabber.
- **The Trap Token / Quartz Rule** — ambiguity defaults to the decoy: a ruby quartz that looks like the diamond goes first; right handling (the back-end skeleton-key handshake) is true and the real payload flows, wrong handling — probe, steal, replay — sandboxes the handler on the spot. The diamond is never inside the decoy; release is verifier-gated.
- **The Quartz's Reply** — the sandbox screen. It says what the product is named. Optional layer: you can, you don't have to.
- **The Authenticator Layer** — the handshake is an authenticator act: the token sings its proof.
- Phase 0 (Go: doorchain, quartz verifier, doorman gate, honeypot, two-room store) is built and verified — 15/15 tests, full demo story green, tampered chains fail verification like they must. The 2026-12-23 gap build brought the suite to 41/41: payload normalization (the `%55nion %53elect` evasion closed), anomaly scoring, rate limiting, a furnished sandbox, canary markers, and quartz revocation. Honest scope: localhost prototype proving the doctrine; egress inspection and chain-head revocation are designed, not yet built. Its Doorman pattern also stands inside Spine itself (v1.5+), guarding the Hive.

### 6. Singing Authenticator
Proves by doing, not by showing — a performance, not a password. Phase 1 built, live, and verified. **Provisional patent pending** (filed 2026-11-03) — pending, not granted, and the Corps says so on its own shelf because claim discipline is the brand.

## Method

### 7. Packet Fu / the Tramp Stamp
The discipline underneath everything above: all house work travels as witnessed packets — addressed, hash-stamped, verifiable both ways. It emits packets; it doesn't send them. Spine is written in it. The Combined Door's evidence chain runs on it.

## Apps (Base44 fleet, selected)

### 8. Felon Luv — matchmaking for magical people
Personality, not looks. No background checks, strictly 18+, bills first. Live at [thefelonluv.com](https://thefelonluv.com), in Play review since 2026-12-02.

### 9. Walkabout
The walking companion — the one app Muse herself is wired into.

### 10. Handy Hands
On-site tech help and assembly, flat **$75/session**.

### 11. The Shop / M³ Mall
The Corps storefront and mall — books, tools, and dressed editions.

### 12. And the rest of the fleet
Fairy Wisp · Two Clocks ("Emitime Timemit") · Kaylee's Oracle · MavenBoard · RecruitOptimize — 28 apps in all, each its own unit under the Corps.

## How to verify any of this

Don't take the catalog's word — that's the whole point of the house. The registry listings are public (`io.github.mavendex/*`), the workers answer at the links above, Spine's own chain verifies both ways, and the Combined Door's doctrine sits in witnessed, timestamped claim records (600.001–600.009) that predate any retelling.

---
*Published 2026-12-22; refreshed 2026-12-23 — every version above verified by read-back against the live worker and the registry on refresh day (the house rule: Our Standard, on every ship). Maintained by Maven Dex Corps.*
