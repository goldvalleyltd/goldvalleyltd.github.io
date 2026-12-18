---
title: "Edge Relief & Web Thickness Constraints: DFM Rules for 3D High-Relief Challenge Coins"
slug: edge-relief-web-thickness
description: "Six edge cuts, six thickness floors — and the web math that decides whether a double-sided high-relief coin survives tooling instead of cold-shutting or punching through."
date: 2026-12-01
topic: "Challenge Coins"
tool: https://goldvalleyltd.github.io/medal-coin-weight-lab/
tool_name: "Challenge Coin & Medal Weight Lab"
image: assets/guides/edge-relief-web-thickness.webp
image_alt: "Macro view of a diamond-cut challenge coin edge showing relief depth"
---

# Edge Relief & Web Thickness Constraints: DFM Rules for 3D High-Relief Challenge Coins

- **Every edge cut has a thickness floor.** Flat works at 2.0 mm (0.079"); diamond-cut needs 3.5 mm (0.138"); lettered needs 4.0 mm (0.157") — order below the floor and the tool cuts into the web.
- **"3.5 mm thick" is ambiguous, and the wrong reading is fatal.** As rim thickness, a 3.5 mm base carries double-sided high relief with a 2.80 mm web. As peak-to-peak total thickness, the same order leaves a 0.30 mm web — below the 1.2 mm (0.047") cold-shut line.
- **Relief height is the budget, thickness is the wallet.** High relief rises 1.60 mm (0.063") per face; two faces plus a 1.5 mm (0.059") safe web need 4.7 mm (0.185") peak-to-peak. Semi-relief at 0.75 mm (0.030") per face fits the same web in 3.0 mm (0.118").
- **The 55–65 g hand-feel band needs more metal than 44 × 3.5 mm holds.** A 44 mm (1.73") H65 brass coin at 3.5 mm reaches 50.4 g (1.78 oz) even in high relief; 55 g needs 4.0 mm (0.157"), 65 g needs about 4.5 mm (0.177").

A challenge coin fails in two places you never see on the artwork: the rim and the web between the two faces. The rim fails when the edge cut is deeper than the coin is thick — the diamond chamfer slices through the base plate. The web fails when two deep reliefs are carved into opposite faces of a blank that cannot carry both — the zinc freezes before the cavity fills, or the stamping die punches clean through. Both are set before tooling, by two numbers: edge cut and thickness. This guide works through both with the engine behind our [Challenge Coin & Medal Weight Lab](https://goldvalleyltd.github.io/medal-coin-weight-lab/), so you can check your coin before the die is cut.

## Six Edges, Six Thickness Floors

The edge is not decoration: it is the last operation on the coin, and it removes metal from the rim — the thinnest structural ring on the piece. The table below sets a minimum coin thickness for each of the six classic cuts, priced in grams by the lab's volume model on a standard 44 mm (1.73") coin at 3.5 mm (0.138") with semi-relief. All six clear the lab's web check at this thickness (core 2.86 mm, OPTIMAL); the floors are about the edge tool.

| Edge cut | Minimum thickness | Volume factor | Zinc 44 × 3.5 mm | Brass 44 × 3.5 mm | Floor driver |
|---|---|---|---|---|---|
| Flat (smooth) | 2.0 mm (0.079") | 1.000× | 37.3 g (1.32 oz) | 47.3 g (1.67 oz) | No cut; the rim is the reference |
| Reeded (milled) | 2.5 mm (0.098") | 0.985× | 36.7 g (1.29 oz) | 46.6 g (1.64 oz) | 96 teeth at 0.5–0.8 mm pitch need rim depth |
| Rope (twisted) | 3.0 mm (0.118") | 0.965× | 36.0 g (1.27 oz) | 45.6 g (1.61 oz) | Raised double-strand relief needs a bevel |
| Diamond-cut | 3.5 mm (0.138") | 0.955× | 35.6 g (1.26 oz) | 45.2 g (1.59 oz) | Diamond chamfer slices through a thinner web |
| Wave (petal) | 3.2 mm (0.126") | 0.960× | 35.8 g (1.26 oz) | 45.4 g (1.60 oz) | Scallops are cut into the die cavity |
| Lettered | 4.0 mm (0.157") | 0.990× | 36.9 g (1.30 oz) | 46.8 g (1.65 oz) | Serial motto on a 3.5–5.0 mm rim needs a split mould |

Two patterns matter. First, the weight cost of an edge is small — the deepest cut, diamond, removes only 4.5% of the coin's volume, about 1.7 g on a 44 mm zinc coin and 2.1 g in brass — so choose an edge for grip and light, never to save weight. Second, brass is a step change: at identical geometry it weighs about 27% more than zinc — the same 44 mm coin is 37.3 g in zinc, 47.3 g in brass, a different feel band with no change to the artwork.

The two strict floors deserve a closer look. Diamond-cut is machined after plating with a CNC diamond tool — the source of its hard specular flash — but the chamfer is cut at an angle into the rim, so below 3.5 mm the tool breaks through the base plate. Lettered edges carry the serial number or unit motto around the rim, and a 4.0 mm rim is the minimum that keeps the characters legible and the three- or four-segment split mould closing cleanly. That is why the classic military coin is specified at 3.5–4.0 mm: the edge, not the face, sets the thickness. Tokens and small runs in the [challenge coin tokens](https://www.goldvalleyltd.com/challenge-coins/tokens/) range often ship flat or reeded — they can hold the thinner blank.

## The Web Between Two Reliefs

Thickness is measured at the rim; relief sits on top of it. That single convention decides whether a coin survives tooling, because the lab's four relief styles rise by very different amounts above the field: flat enamel 0.0 mm, stamped 2D 0.35 mm (0.014"), semi-relief 0.75 mm (0.030"), deep high relief 1.60 mm (0.063") per face. The web is the metal left between the two faces after the enamel recesses are cut: base thickness minus twice the recess depth (0.35 mm per face for high relief), flagged CRITICAL below 1.2 mm (0.047") and MARGINAL below 1.6 mm (0.063").

| Base thickness (44 mm zinc, high relief) | Engine web | Coin weight |
|---|---|---|
| 3.0 mm (0.118") | 2.30 mm (0.091") | 34.6 g (1.22 oz) |
| 3.5 mm (0.138") | 2.80 mm (0.110") | 39.7 g (1.40 oz) |
| 4.0 mm (0.157") | 3.30 mm (0.130") | 44.8 g (1.58 oz) |
| 4.5 mm (0.177") | 3.80 mm (0.150") | 49.9 g (1.76 oz) |
| 5.0 mm (0.197") | 4.30 mm (0.169") | 55.0 g (1.94 oz) |

Every row passes the lab's web check — even 3.0 mm — because the lab measures thickness at the rim and treats relief as added metal. That is the correct reading — and the trap, because the purchase order rarely says "rim thickness". If the shop reads 3.5 mm as peak-to-peak total thickness, the arithmetic flips. The web becomes total thickness minus both reliefs:

$$T_{web} = T_{total} - (T_{relief\_front} + T_{relief\_back})$$

At 3.5 mm total with 1.60 mm relief on each face, the web is 3.5 − 1.6 − 1.6 = 0.30 mm (0.012"), a quarter of the 1.2 mm critical line. Holding a 1.5 mm (0.059") safe web under that reading needs 1.6 + 1.6 + 1.5 = 4.7 mm (0.185") on the order. Semi-relief is forgiving: 0.75 mm per face leaves a 2.00 mm (0.079") web at 3.5 mm total, stamped 2D leaves 2.80 mm (0.110") — which is why this failure belongs to double-sided high relief specifically, not to relief in general.

The fix costs nothing at the tooling stage and everything after it: write rim thickness on the drawing, state the relief height per face beside it, and hold a 3.5 mm (0.138") base for any double-sided high-relief coin. The lab's high-relief style carries exactly that rule, and at that base the web is 2.80 mm with room to spare. Three more shop rules protect the web: hold the draft angle at 1.5°–3.0° so deep relief releases without tearing, keep adjacent walls within a 1:1.5 ratio so one side does not freeze while the other fills, and offset deep recesses front-to-back so the thinnest points do not line up.

## How Thin Webs Fail

A thin web does not announce itself on the artwork. It shows up in the press, in three failures — each pointing at a different number on the order.

**Cold shut in die-cast zinc.** Molten Zamak 3 must cross the full diameter of the coin through a web that may be only a millimetre thick. When the web is too thin, the flow front freezes before the cavity fills, and the coin comes back with a visible flow line across the field — a cold shut — or missing fill at the far rim. The lab flags any web under 1.2 mm as a critical cold-shut risk, and under 1.6 mm it warns to offset the front and back recesses so the freezing fronts do not meet at one thin point. The cure is thickness or heat — thickness is the one the buyer controls.

**Punch-through in stamped brass.** Stamped H65 brass fails differently. Its cold-worked rise is capped near 0.8 mm (0.031"), against 3–5 mm of sculptural rise in die-cast zinc — so a brass blank ordered for deep relief gets its die driven into metal that cannot flow. Below a 1.2 mm web the die can punch clean through the base plate, ghosting the front relief onto the back face. The same 1.2 mm line governs both alloys, for opposite reasons: zinc fails by freezing, brass by force.

**Die cracking and sink marks.** A web that survives the first shot can still kill the tool. Deep relief on both faces concentrates stress at the thinnest section of the die, and a die that cracks at 10,000 shots instead of lasting 50,000–100,000 turns a cheap coin expensive. The subtler symptom is the sink mark: a high relief on one face pulls metal as it cools and dimples the flat field on the other — which is why the shop's fix for a one-sided monument relief is a balancing recess or a light waffle texture on the reverse, never a thinner base.

Weight is the last check. The 55–65 g band that reads as a proper challenge coin is not reachable at 44 × 3.5 mm: a 44 mm H65 brass coin at 3.5 mm computes as 50.4 g (1.78 oz) in high relief, 48.1 g (1.70 oz) with a diamond-cut edge — both short of 55 g. The same coin reaches 56.9 g (2.01 oz) at 4.0 mm and 63.3 g (2.23 oz) at 4.5 mm; in zinc it is 39.7 g (1.40 oz) at 3.5 mm. So if the brief says "heavy, like the real thing", the answer is a 4.0–4.5 mm brass blank with a diamond or reeded edge — not thicker zinc, and not a 3.5 mm blank with deeper relief. Run your specification through the [Challenge Coin & Medal Weight Lab](https://goldvalleyltd.github.io/medal-coin-weight-lab/) before approving artwork: enter diameter, thickness, relief, alloy, and edge cut for weight, web verdict, and tactile grade. If the lab flags the web, change the thickness — not the relief.

> **📋 Copy-Paste Spec for Your Custom 3D High-Relief Challenge Coin RFQ:** Shape: round, 44 mm × 3.5 mm (1.73" × 0.138") rim thickness, as stated on the drawing. Alloy: Zamak 3 die-cast zinc (6.6–6.7 g/cm³) or H65 stamped brass (8.4–8.5 g/cm³, ASTM C26800). Relief: 3D deep high relief, 1.60 mm (0.063") per face; net web ≥ 1.5 mm (0.059"), never below 1.2 mm (0.047"). Edge: diamond-cut (≥ 3.5 mm) or lettered (≥ 4.0 mm); reeded for thinner blanks. Draft 1.5°–3.0°; adjacent wall ratio ≤ 1:1.5; front/back deep recesses offset. Finish: per plating chart; salt spray 48–72 h; AQL 1.5 Major / 4.0 Minor. MOQ 300 pcs; sample 3–7 working days; bulk 12–18 working days.

## Frequently Asked Questions

### Can I order a 3.5 mm coin with diamond-cut edge and double-sided high relief?

Yes — 3.5 mm is the diamond-cut floor and the lab's minimum base for high relief, and the engine rates it OPTIMAL with a 2.80 mm web. The condition is that 3.5 mm means rim thickness on the drawing — if your supplier reads it as peak-to-peak total thickness, the web collapses to 0.30 mm and the coin cannot be made. State "rim thickness 3.5 mm, relief 1.60 mm per face" on the order.

### Why does the same coin weigh less in zinc than in brass?

Density. Zamak 3 zinc is 6.6–6.7 g/cm³ and H65 brass is 8.4–8.5 g/cm³, so at identical geometry brass weighs about 27% more — a 44 mm coin at 3.5 mm is 37.3 g in zinc and 47.3 g in brass with semi-relief. It is also why zinc carries 3–5 mm of sculptural relief while stamped brass is capped near 0.8 mm: zinc is cast liquid, brass is coined solid.

### My coin is 44 mm and 3.5 mm but feels light. What do I change?

Add thickness or switch alloy, in that order. At 44 × 3.5 mm the heaviest honest combination — H65 brass, high relief, flat edge — is 50.4 g, short of the 55 g band. Going to 4.0 mm reaches 56.9 g; 4.5 mm reaches 63.3 g. Deeper relief alone adds almost nothing: high relief instead of semi-relief adds about 3 g. Do not chase weight with a bigger diameter unless the artwork wants it — diameter is the most expensive lever.

Browse the full range at [custom challenge coins](https://www.goldvalleyltd.com/challenge-coins/), including [corporate challenge coins](https://www.goldvalleyltd.com/challenge-coins/corporate/).

<!--
FACT-CHECK — GH-005 edge-relief-web-thickness
Every quantitative claim in this draft, with its source.

1. Edge minimum thickness (flat 2.0 / reeded 2.5 / rope 3.0 / diamond-cut 3.5 / wave 3.2 / lettered 4.0 mm).
   Source: PRD 奖牌与挑战币克重评估.md §3.2 edge DFM table (shop measured floors).
2. Edge weights on 44 mm x 3.5 mm semi-relief (zinc 37.3/36.7/36.0/35.6/35.8/36.9 g; brass 47.3/46.6/45.6/45.2/45.4/46.8 g; volume factors 1.000/0.985/0.965/0.955/0.960/0.990; core 2.86 mm OPTIMAL for all).
   Source: engine estimateCoin() + evaluateCoinPhysics() run 2026-12-01 (ghpages-gh005-compute.js §1). Zinc tactile scores 77/80/79/78/74/77 STANDARD (diamond/reeded/rope get the +4 edge bonus in physics.js).
3. Diamond-cut removes 4.5% of volume (1 - 0.955); rope 3.5% (engine), wave 4.0%, reeded 1.5%, lettered 1.0%.
   Source: engine EDGE_CUTS volumeFactor values. NOTE — PRD §3.2 table lists different factors (rope 1.015, diamond-cut 0.965, wave 0.980, lettered 0.995): the PRD's rope factor above 1.0 treats the raised rope as added metal, while the engine models every edge as a cut. Article follows the engine; discrepancy logged here.
4. Reeded edge: 96 teeth (engine EDGE_CUTS desc), pitch 0.5-0.8 mm.
   Source: engine desc + teardown 金属币的系统性拆解.md §三·1.
5. Lettered edge on a 3.5-5.0 mm cylinder; split mould with three or four segments; serial 001-500.
   Source: teardown §三·1 (laser lettering on the 3.5-5.0 mm edge cylinder) + PRD §3.2 (split mould) + engine EDGE_CUTS desc (serial 001-500).
6. Diamond-cut machined after plating with a CNC diamond tool.
   Source: teardown §三·1.
7. Relief heights (flat-2d 0.0 / stamped-2d 0.35 / semi-3d 0.75 / high-3d 1.60 mm per face; high-3d spans 1.2-2.0 mm).
   Source: engine RELIEF_STYLES (deltaThicknessMm is NOT the relief height; the 1.60 mm figure is the style's nominal rise; high-3d desc says rising 1.2-2.0 mm).
8. Engine web table (44 mm zinc high-3d, flat edge): base 3.0/3.5/4.0/4.5/5.0 mm -> core 2.30/2.80/3.30/3.80/4.30 mm, all OPTIMAL; weights 34.6/39.7/44.8/49.9/55.0 g; effective thickness 3.40/3.90/4.40/4.90/5.40 mm.
   Source: engine run 2026-12-01 (§2). Engine core = thickness - 2 x enamelRecessDepthMm (0.35 mm per face for high-3d). Engine flags core < 1.2 mm CRITICAL, < 1.6 mm MARGINAL (physics.js).
9. PRD relief-based web: T_web = T_total - (relief front + relief back); high-3d at 3.5 mm total -> 0.30 mm; 1.5 mm web needs 4.7 mm total; semi-3d at 3.5 mm -> 2.00 mm; stamped-2d -> 2.80 mm.
   Source: PRD §3.3 formula with engine relief heights (1.60/0.75/0.35 mm). Arithmetic, not an engine output. The two "webs" measure different things and agree once the convention is stated: the PRD web (peak-to-peak reading) equals the base plate thickness, and the engine web (rim-thickness reading) is the metal between the enamel basins. The article presents the 0.30 mm case as the misread-spec trap, not as a lab verdict.
10. Lab high-3d rule: requires >= 3.5 mm base thickness.
    Source: engine RELIEF_STYLES high-3d desc ("requires >= 3.5 mm base thickness").
11. Draft angle 1.5-3.0 deg; adjacent wall thickness ratio <= 1:1.5.
    Source: engineering-params.md §五 (die-cast wall table: draft 1.5-3.0 deg; wall ratio <= 1:1.5 to avoid warping).
12. Stamped brass semi-relief capped near 0.8 mm; zinc die-cast sculptural relief 3-5 mm.
    Source: teardown §一 (zinc true 3D 3-5 mm; brass semi-relief <= 0.8 mm) + medal teardown §一 (copper plate 500T up to 2.0-5.0 mm noted as the thick-plate exception, not cited in body).
13. Brass ~27% heavier than zinc at identical geometry (8.5/6.7 = 1.269).
    Source: arithmetic from densities in engineering-params.md §三 (zinc 6.6-6.7, brass 8.4-8.5 g/cm3) + engine MATERIALS (6.70 / 8.50).
14. 55-65 g band check: 44 x 3.5 mm H65 high-3d flat 50.4 g (1.78 oz), diamond-cut 48.1 g; 4.0 mm -> 56.9 g (2.01 oz); 4.5 mm -> 63.3 g (2.23 oz); 5.0 mm -> 69.8 g. Zinc 44 x 3.5 high-3d 39.7 g.
    Source: engine run 2026-12-01 (§4). Confirms the Phase 2 QC item again: 55-65 g is NOT reachable at 44 x 3.5 mm; it needs 4.0-4.5 mm in brass. High relief over semi-relief on the same blank adds ~3 g (47.3 -> 50.4 g brass).
15. Die life 50,000-100,000 shots; sampling 3-7 working days; bulk 12-18 working days; MOQ 300; salt spray 48-72 h; AQL 1.5 Major / 4.0 Minor.
    Source: engineering-params.md Tier 1 + §五 (same figures as GH-001/GH-003 items).
16. Zinc dense surface layer 0.10-0.15 mm; offset front/back recesses to avoid shrinkage porosity.
    Source: engineering-params.md §五 + engine physics.js MARGINAL warning text. Dense-layer figure not used in the body (kept here for the record).
17. H65/C26800 (ASTM C26800, GB/T 5231); do NOT write C26000.
    Source: 2026-11-16 user decision (option A); engine MATERIALS key cu-c268.
18. Zinc alloy is not food grade; no food-contact claims in this guide. The guide covers coins only.
    Source: 2026-11-16 user decision (task body).
19. Outbound links verified 200 before publishing (2026-12-01): challenge-coins/tokens/, challenge-coins/corporate/, contact-us/, challenge-coins/ (all 200 via curl -L).
20. Word count: body wc -w + 13 title words; target 1800-2200 (counted after drafting, see run log).
-->
