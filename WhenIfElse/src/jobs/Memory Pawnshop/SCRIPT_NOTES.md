# 14. Your First Shift at the Memory Pawnshop

**Keyword folder:** Memory Pawnshop  |  **World:** MEMORY  |  **Status:** Script approved by the creator on 7 December 2026; narration fingerprint recorded in ../SCRIPT_APPROVAL.json.

`script.txt` contains the selected spoken narration only. This companion contains the development decisions and full directed script. Fiction framing and beat instructions are visual/editorial, never TTS input.

**Narration:** 1,075 words. At 150 words/minute: 7:10. Planned pauses/visual holds: 7 seconds. Estimated total: **7:17**. Beat ranges below are word-based estimates, not audio alignment or export boundaries.

## Premise and promise

You are Vale Exchange's new clerk. A baker offers her first-love memory as collateral for an oven repair. The ticket's tiny scope field forces you to choose between a quick valid signature and a slower, more precise agreement that leaves the customer in charge.

Learn what a memory pawn ticket actually secures, what its expiry changes, and what responsible consent looks like when understanding cannot remove every uncertainty.

## World card

| Field | Definition |
|---|---|
| Baseline | Ordinary work, repairs, payment delays, loans, written notes and adult choices remain; no real lending rate or legal entitlement is asserted. |
| Altered Rule | A person can voluntarily transfer a bounded lived experience as a single instance, losing experiential access until it is consensually transferred back. |
| Scope | Same MEMORY mechanics as episodes 1 and 11. Facts, skills, separate memories, affection and identities do not transfer. |
| Timing | Established Vale Exchange business; new clerk's first customer. No necessary chronology relative to other cases. |
| Mechanics | A pawned experience enters locked custody and is not experienced by staff or shoppers. Redemption within the written term permits return by donor/custodian consent. On expiry shop may offer a new transfer to a buyer; loss of availability is a contractual possibility, not a second power. No copies or experiential previews. Return removes the instance from custody; knowledge of intervening events remains. |
| Alternatives | Borrowing, delaying work, selling goods, using savings, narrowing the offered experience and refusing the loan remain possible. Mara can choose among them without being treated as incapable. |
| Adaptations | This shop permits bespoke scope and advances based on the bounded item. Staff can ask clarification and obtain supervisor signoff; they cannot rewrite consent afterward or guarantee repayment. |
| Tradeoff | A smaller collateral memory preserves more of a first-love day but secures less cash. Mara redirects sign savings and bears a real cost; a careful process does not make loss fully imaginable. |
| Status | Proposed MEMORY sequel; fictional terms and outcomes, not financial advice. |

## Packaging

1. **Your First Shift at the Memory Pawnshop** — New clerk's hand over a ticket ITEM: FIRST LOVE; underneath, blank field EXACT SCOPE.

2. **Your First Customer Wants to Pawn Her First Kiss** — Ticket split between 30 DAYS and a tiny event boundary; text WHAT LEAVES?

## Two recommended openings — actual hookscore panels

Five alternatives were evaluated by the installed `yt-script/hookscore.py`. These are the two highest computed scores; ties preserve authored order. It measures lexical specificity, direct address, stakes words, curiosity words, and brevity using fixed heuristics. It does not measure retention, audience preference, factual truth, emotional strength, or virality. A low direct-address score can suit this channel’s third-person Archivist voice. Author-selected formula below describes narrative intent; the automatic classifier only matches wording. Fictional artifacts are clearly labeled reconstructions, not real receipts proving a factual claim.

### 1. Selected

> Your first customer wants to pawn her first love. Before you sign, one empty box tells you what she could lose.

```text
SPECIFICITY   40/100
ADDRESS      100/100
STAKES        74/100
CURIOSITY     58/100
BREVITY      100/100
VERDICT       61/100 (WORKABLE)
Classifier   The Warning
```

**Writing formula:** The Direct Address. Places the viewer in a specific clerk role and makes the scope field immediately consequential.

### 2. Alternative

> What would you ask before accepting someone's first love as collateral? Your first shift begins with a ticket nobody has finished filling.

```text
SPECIFICITY   40/100
ADDRESS       96/100
STAKES        48/100
CURIOSITY     75/100
BREVITY      100/100
VERDICT       59/100 (WORKABLE)
Classifier   The Question
```

**Writing formula:** The Question. Turns a clear artifact into a practical question, without falsely claiming it came from audience search data.

All five alternatives and all measured panels are preserved in `hooks.txt` and `hook-scores.json`.

## Causal outline

1. First-love ticket has blank scope -> define pawn custody and expiry -> establish customer's oven repair need.
2. Customer accurately repeats loan terms -> clerk spots broad item label -> ask what exact experience will leave.
3. Full afternoon includes more than kiss -> narrowing is technically allowed -> lower collateral offer creates cash shortfall.
4. Present alternatives without declaring customer incapable -> Mara redirects sign savings and knowingly chooses smaller pawn -> clerk documents all boundaries.
5. Experience unavailable during loan -> customer makes new memories without faking recovery -> timely redemption returns only the single instance.
6. Ticket returns as precise account of consent, not proof that uncertainty was eliminated.

## Complete directed script

The Archivist narrates all quoted character speech. No additional actor, cloned voice, music, effects, or footage is authorized by these notes. Planned silence means a pause in narration, not a new audio asset.

### Beat 01 — Your first item (0:00–0:28; hook)

[ON SCREEN: Ticket ITEM FIRST LOVE / EXACT SCOPE blank; immediate label A fictional case from The Else Archive; MEMORY. New clerk's sleeve and Mara's pen.]

**Narration**

Your first customer wants to pawn her first love. Before you sign, one empty box tells you what she could lose. Under item, she has written First Love. Under exact scope, nothing. This world lets people move a lived memory into somebody else's custody. They lose access to the experience until it returns. Your customer is waiting with a pen. Her name is Mara. She has already read the terms.

**Sound:** Archivist narration only; second person is a fictional role, not an instruction to the real viewer to lend.

**Continuity:** Blank scope field will drive agreement and final return.

**Production:** Counter macro and legible editable ticket; no new asset generation.

### Beat 02 — What the ticket does (0:28–1:06; turn / mechanics)

[ON SCREEN: Single instance diagram: Mara -> sealed custody -> return by redemption OR later sale after expiry. EXPIRY DATE AND TIME highlighted.]

**Narration**

Your job is to decide whether this is an offer you can responsibly accept, then record exactly what the customer chooses. A pawn is a loan secured by an item. At Vale Exchange, the item stays in locked custody for thirty days. Repay by the expiry and the memory can move back. Miss it, and the shop may transfer it to a buyer. No copy remains for Mara. Facts and photographs remain hers. So do her other memories. Your supervisor, Iona, points to the expiry field. Write the date and the time, she says.

**Sound:** Narration only.

**Continuity:** Custody is not an experienced staff preview; financial terms are local fiction.

**Production:** Reusable transfer tiles, charcoal-knit Iona at adjacent desk.

### Beat 03 — The repair (1:06–1:43; person / stakes)

[ON SCREEN: Mara in flour-marked apron and brown coat; repair quote, unpaid catering invoice, sign sketch and partial loan offer at counter.]

**Narration**

Mara runs a bakery. Its oven needs a replacement part before she can fill next week's orders. A catering invoice will probably cover the repair, but the customer paying it has not confirmed the date. She could wait and cancel the orders. She could ask a friend for a loan; she has asked, and the friend offered part. She could spend the money saved for a new sign. That would still leave a gap. The first-love memory would secure a larger advance. She expects to redeem it. The ticket cannot promise that she will.

**Sound:** Narration only.

**Continuity:** Income date uncertain, not guaranteed in defiance of stated risk; no imaginary total absence of alternatives.

**Production:** Paper and small bread bag props convey bakery without another set.

### Beat 04 — She knows the terms (1:43–2:22; first discovery)

[ON SCREEN: Consent checklist with factual understanding confirmed, then return to blank scope. No distress equals incapacity indicator.]

**Narration**

You ask Mara to explain what she thinks will happen. She describes it accurately. She will still know whom she loved. She will still care about the people in her life. She will lose the ability to relive the pledged experience. If the loan expires and a buyer takes it, getting it back will require that buyer's agreement. Being worried about an oven has not made her unable to choose. Your manual says informed agreement is required. It does not say that someone must feel cheerful before a signature counts. You are almost ready to proceed.

**Sound:** Narration only.

**Continuity:** Adult agency respected; knowledge and capacity to love never collateral.

**Production:** Held seated posture and form inserts rather than face acting.

### Beat 05 — One ordinary question (2:22–3:00; artifact discovery)

[ON SCREEN: Ticket label branches into walk, bench kiss, missed bus and awning tiles. Scope remains unsigned and transfer has not occurred.]

**Narration**

Then you ask her what First Love means on this ticket. Mara describes the first afternoon she spent with Ana. A walk beside the river. An argument about the quickest route. A kiss on a bench. Later, missing the bus and laughing under a shop awning. The shorthand fits in the item box. The afternoon contains several experiences. You ask which of them she intends to pledge. Mara puts down the pen. She thought the label meant the kiss. The draft valuation assumed the whole agreed afternoon. Both of you were using ordinary words.

**Sound:** Narration only; pause at pen set down.

**Continuity:** No already completed vague transfer; mismatch caught before agreement.

**Production:** Abstract object/silhouette tiles, no kissing facial animation or detailed flashback set.

### Beat 06 — A smaller offer (3:00–3:39; consequence)

[ON SCREEN: Two offers: full afternoon and bounded kiss, with lower advance for narrower item. Source boundaries marked before transfer.]

**Narration**

Iona checks the proposed boundary. A bounded memory of the kiss can be pledged on its own. This is no new power; the shop already transfers agreed events rather than words printed in a catalog. But a shorter experience attracts a smaller advance here. Mara would keep the walk, the argument, and the rain under the awning. She would need to find more money for the repair. You lay both offers side by side, including their repayment amounts. A smaller box on the ticket has produced a smaller number. Precision has made the decision clearer, not painless.

**Sound:** Narration only.

**Continuity:** Narrowing means distinct bounded event, not cloning or arbitrarily keeping emotional component of same instance.

**Production:** Typeset comparison; omit exact amounts unless all prop arithmetic is approved consistently.

### Beat 07 — Whose choice (3:39–4:21; decision)

[ON SCREEN: Mara moves sign sketch aside and selects narrower offer. Clerk's hands withdraw, leaving documents within her reach.]

**Narration**

You could recommend the larger loan because it solves the repair. You could refuse both because you cannot make Mara experience the future cost in advance. Neither response belongs on the ticket as her decision. You explain what each offer changes, then let her look at the papers without talking over her. She chooses the smaller memory. She will use the sign savings and her friend's offer for the rest. The bakery will keep its faded lettering a little longer. She would rather postpone the sign than pledge the whole afternoon. You record that plan without calling it the correct answer.

**Sound:** Narration only; brief quiet after alternatives presented.

**Continuity:** Mara chooses; clerk neither overrides agency nor signs on her behalf.

**Production:** Counter staging makes control of paper and pen visible.

### Beat 08 — The signed boundary (4:21–5:02; commitment)

[ON SCREEN: Exact bench-event boundaries, 30-day expiry at 17:00, REMOTE PAYMENT ACCEPTED / RETURN BY APPOINTMENT. Single tile enters sealed custody.]

**Narration**

The final description begins at the bench, just before the kiss, and ends when they stand to leave it. Mara reads it back. You confirm the thirty-day date, the time, and the ordinary payment methods. She can pay remotely before expiry and arrange the return appointment afterward; a closed shop door will not secretly shorten her deadline. Iona signs off the revised offer. Mara signs the consent. One experience enters locked custody. Nobody behind the counter gets to try it. You give her a factual copy of the description and a ticket for something she can no longer relive.

**Sound:** Narration only.

**Continuity:** Same expiry and no new surprise fees; no staff preview or generic whole-love transfer.

**Production:** Hero ticket, scope form, one locked storage indicator; no clinical apparatus.

### Beat 09 — Living in the interval (5:02–5:41; consequence)

[ON SCREEN: Mara at counter with updated invoice; bench object tableau empty, no recovered-memory glow. Adjacent retained-event tiles remain.]

**Narration**

A week later, Mara stops by with a revised payment estimate. The oven works. The catering money is still pending. She has visited the river bench and found that knowing its importance feels different without the event behind it. The place does not play her memory back. She can remember the walk and the missed bus because she did not pledge those experiences. She can also remember this new visit. She says the missing part is harder to describe than the form suggested. She does not ask you to pretend that means she never understood the form.

**Sound:** Narration only.

**Continuity:** No diagnosis or universal statement about loss; particular customer reports her experience.

**Production:** One simple bench graphic, shop reuse; no extra voice or river footage.

### Beat 10 — Day twenty-eight (5:41–6:21; resolution)

[ON SCREEN: DAY 28 payment confirmed, custody match, one tile returns. Ticket marked REDEEMED; exact scope remains unchanged.]

**Narration**

On day twenty-eight, Mara repays. The catering payment has arrived in time. You check the ticket against the custody record and arrange the return with her consent. The single experience moves back. The loan closes. Nothing erases the weeks when she knew the bench mattered but could not remember why it had felt that way. Those weeks are part of her life now, too. She still has the old sign. She asks you to keep the precise description on the closed ticket. It records the choice she actually made, instead of the larger one you almost assumed.

**Sound:** Narration only; pause before closed ticket.

**Continuity:** Successful redemption before day30; no automatic return, duplication or erasure of intervening events.

**Production:** Same macro angle as opening, return arrow and redeemed stamp.

### Beat 11 — The box that mattered (6:21–7:00; payoff)

[ON SCREEN: Opening blank field dissolves to final precise event boundary; walk and awning remain outside bracket.]

**Narration**

That empty box was the most important part of your first ticket. The signature could establish agreement only after there was something precise to agree about. You did not need to discover a hidden incapacity or rescue Mara from her own judgment. You needed to notice that First Love meant different things on two sides of the counter. The form now records a bench, a boundary, a deadline, and a return. It leaves a whole afternoon outside the loan. Your first customer understood the terms. Your first useful act was helping make those terms describe her choice.

**Sound:** Narration only.

**Continuity:** Opening artifact's role fully answered; no claim that all uncertainty was removed.

**Production:** Document comparison and final diagram only.

### Beat 12 — The next signature (7:00–7:17; close)

[ON SCREEN: Fresh unsigned ticket with exact scope empty, clerk and new customer's hands only. One final question.]

**Narration**

The next customer sits down. You turn the form so both of you can read it. Before the signature, there is room for a question. What would you need the ticket to say before you handed over a memory?

**Sound:** Narration only, then end.

**Continuity:** One viewer ask; next customer is a closing image, not an unresolved second plot.

**Production:** Reuse counter and blank document template.

## Research and fictional boundaries

All lending arrangements, choices, timing and transfer mechanics are fictional. Ordinary pawn mechanics supplied a structural analogy; this is not financial advice, a real regulated product or a claim about consent law. The narrator's second-person clerk is a fictional role. Anxiety is not treated as incapacity, and a signature does not guarantee an anticipated emotional outcome. Search failed with HTTP400; cited pages were actually read by direct public HTTP.

- [Cornell Legal Information Institute — Pawn](https://www.law.cornell.edu/wex/pawn) — Public page read through PowerShell HTTP 7 December 2026. Supports the ordinary concept of collateral, a specified redemption period and possible sale after nonpayment. All memory eligibility, custody, deadlines and payment rules here are invented.
- [OpenStax Psychology 2e — How Memory Functions](https://openstax.org/books/psychology-2e/pages/8-1-how-memory-functions) — Public page read by HTTP 7 December 2026. Background distinction of kinds of memory; not support for surgical experience boundaries or literal transfers.

These sources ground only the stated background points. None establishes that the altered rule is possible or that this fictional social outcome is inevitable.

## Proposed canon update

- Vale Exchange can hold a single experience as sealed collateral without anyone experiencing it. No copies or staff previews.
- Mara's collateral is the bench event around a first kiss with Ana, not capacity to love or the whole afternoon. Separate memories remain hers.
- For this ticket: 30-day expiry at17:00; remote repayment accepted before deadline, physical return appointment may follow. These are local contract choices.
- Mara chooses reduced advance plus sign savings and a partial friend loan; redeems on day28. The closed ticket retains precise scope; new memories formed during loss remain.

## Production requirements

- One reusable Vale Exchange counter; Iona charcoal knit, new clerk cream cuff, Mara brown coat over flour-marked apron.
- Editable ticket and scope field, two offer sheets, repair/catering documents, old sign sketch, sealed custody graphic.
- Bench and awning represented by simple object diagrams; no romantic lip-sync, generated voices or stock footage.
- Single Archivist narration; silence/holds only, additional sounds require approval later.

Shared visual authority: `src/reference-assets/MANNEQUIN_DOC_PROMPT.md` and `MANNEQUIN.md`. Glossy faceless mannequins, textured sets, motivated light, legible typeset artifacts, restrained white/red documentary graphics. Camera and posture carry emotion; no facial animation. Exact shot timing, asset availability, voiceover alignment and rendered appearance remain production tasks for one explicitly selected video under `src/AGENTS.md`.

## Editorial and continuity audit

**Ending:** Opening empty box causes the entire negotiation. Narrowing it preserves other memories at a visible cash cost. Return resolves the pawn outcome; final ticket records informed choice rather than a clerk's rescue or an impossible certainty.

**Continuity:** Mechanics match episodes1/11. Custody never duplicated. Early expiry branch stated and remote payment removes a fake closed-door obstacle. Payment arrives by day28 as a contingent event, not guarantee. Customer retains agency, feelings and factual knowledge throughout. Transfer return leaves intervening experience intact.

Mechanical writing checks: five scored hooks; selected hook matches the opening narration; every beat includes visual, sound, continuity and production directions; narration count excludes notes and alternate hooks; source JSON and spoken file are retained. Artistic and rule review is documented above, not claimed as a measured audience result.

## Copy-ready narration

Copy the complete contents of the adjacent `script.txt` for the chosen narration. Keep this notes file alongside it for visual production.

```text
Use jobs/Memory Pawnshop/script.txt as the narration draft.
Use jobs/Memory Pawnshop/SCRIPT_NOTES.md for the beat directions and proposed world rules.
Review the writing before recording. Production requires a separate request selecting this video.
```

ship it, or change it?
