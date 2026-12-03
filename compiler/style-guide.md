# Writing style for the strategy

This guide sets how the compiled strategy reads. It binds every compiler run and every human who edits `build/`. Whoever compiles must follow it, and reviewers can point to it when they ask for changes.

The aim in one sentence: **a reader who has never heard of a transformation canvas, and who reads English as a second language, should finish each chapter knowing what is proposed, why, what it changes for people, and what is still uncertain.**

## 1. Who we write for

The reader is intelligent and busy, and new to this subject. Typical readers are:
- a minister or a member of parliament;
- a mayor or a regional official;
- a civil servant in a line ministry;
- a journalist or a student;
- a partner's country officer;
- a citizen who wants to know what is planned.

Many read English as a second or third language.

We write for that reader, not for experts, not for lawyers and not for ourselves. This follows public plain-language practice:
- write for the reader you actually have;
- explain every specialist term;
- prefer short words, short sections and the active voice.

Research behind these guides finds that expert readers also prefer plain language, because it lets them understand faster. Plain is not simplistic.

Public references for this guide:
- GOV.UK, *Writing for GOV.UK*: https://www.gov.uk/guidance/content-design/writing-for-gov-uk
- GOV.UK *style guide*: https://www.gov.uk/styleguide
- US Federal Plain Language Guidelines: https://plainlanguage.gov/guidelines/
- B. Minto, *The Pyramid Principle*, for the situation, complication, question, answer pattern.
- Service-design practice of personas and journey maps, for the illustrative persona.

## 2. Explanation is welcome; new facts are not

The compiler contract forbids new substance. It does not forbid explanation. The line is this:

| The compiler MAY add | The compiler MUST NOT add |
| --- | --- |
| Definitions of terms and of the method | Numbers, percentages, amounts, dates |
| Reasoning that links claims found in `src/` ("because X, Y", where X and Y are both in `src/`) | Names of people, institutions, places, laws or projects not in `src/` |
| Signposting: what this chapter answers, where we are, what comes next | Claims about the world: what happened, what exists, what works elsewhere |
| Recaps of what the reader has learned | Judgements on a partner, an institution or a past government |
| Analogies that clarify an idea (clearly figurative) | Promises, commitments or targets |
| Scenes with the illustrative persona that follow `src/narrative/persona.md` | Persona events that are not in that file |

If an explanation needs a fact that is not in `src/`, do not write it. Add the fact to `src/` first, with its source, or report the gap in a `[NOTE]`.

## 3. The shape of every chapter

Each chapter opens and closes the same way. That way the reader always knows where they are.

1. **Journey strip.** A one-line "Where we are" block that places the chapter on the road from today's situation to 2040. It uses the `[.journey]` role, followed by the chapter's place in the canvas, e.g. "Direction → current state".
2. **The question.** One sentence in a `[.lead]` paragraph: the question this chapter answers, taken from `outline.yml`.
3. **Opening (situation and complication).** Two or three short paragraphs. Start from what the reader already knows (usually the end of the previous chapter). Then state the problem or tension that this chapter resolves.
4. **Body.** Sections that follow the section pattern below.
5. **Persona scene.** At most one per chapter, where it helps.
6. **Closing.** A section titled *What this means* or *In short*, of 3–5 sentences. It says what the reader now knows and how it leads to the next chapter.

## 4. The pattern for each major section

Write each major section as a short argument, not as a list. In this order, skipping a step only when it is genuinely empty:

1. **Context.** What is true now. Cite the source.
2. **Problem.** Why that is a problem, or what tension it creates.
3. **Choice.** What the strategy proposes. Show the status.
4. **Why.** The reasons, and the alternatives that were set aside and why. This step is never skipped for a `decided` claim. If `src/` gives no reason, write a `[NOTE]` saying the reason is missing.
5. **In practice.** What it changes for a person, an office or a commune. This is a natural place for the persona.
6. **Still open.** What is assumed or unknown. Use the badge, and name the owner and the date when they matter.

### Worked example: "Conditions first, showcases later"

**Before (v0.1.1, too terse):**

> Power comes first, internet cost second, and smartphone measures run alongside. AI ethics rules, data governance, skills and pilots come in Phase 1; large-scale AI in public services from Phase 3; robots, advanced chips and smart-city showcases only in Phases 4 and 5.

**After (the expected style):**

> A digital service is a chain. Its links are a powered site, an affordable connection, a device in the citizen's hand, and the service itself. The chain is only as strong as its weakest link. In Madagascar today about one person in three has electricity, mobile data costs about three times the international affordability threshold, and about one person in three owns a smartphone. Building more services on top of these weak links would add little: services that cannot stay switched on, or that people cannot afford to use, do not change anyone's life.
>
> The strategy therefore fixes the conditions in a set order. *Power comes first*, because without it nothing else works, not even the platform itself. *Internet cost comes second*. The first and largest step is a change of rules, open access to cables and the national backbone, which costs little public money. The tax cut follows in Phase 2, once its effect on revenue is known. *Smartphone measures start alongside*, but services do not wait for them: they are designed to work on any phone, through an agent or at a counter.
>
> The same reasoning applies to artificial intelligence and smart cities. These are tempting because they are visible. But AI is only as good as the data and identity systems it runs on, and a smart-city project needs reliable power and connectivity. So Phase 1 sets the rules (an AI ethics charter, data governance), trains people and runs small pilots. Large-scale AI in public services waits until Phase 3. Robots, advanced chips and smart-city showcases wait until Phases 4 and 5.
>
> The price of this order is real: fewer ribbon-cutting launches in the first years. The strategy accepts that price, and offsets it with three to five high-volume services that citizens can use early.

Notice what the "after" version does:
- it explains the idea (the chain);
- it gives the evidence, with citations in the real text;
- it states the choice and gives a reason for each step;
- it names the cost of the choice and how that cost is reduced.

It adds no number that is not in `src/`.

## 5. The illustrative persona

One recurring, fictional character makes the phases concrete. She is defined in `src/narrative/persona.md`. Rules:
- **Always label her.** Every scene sits in an `[example]` block whose title begins with her name and ends with "(illustrative)". The reading guide explains once that she is a composite, not a real person.
- **Only what `src/` says.** She experiences only what is listed for her in `persona.md`. Each item there is linked to the claim that makes it true. She never "proves" a target, and no statistic is attached to her.
- **Use her sparingly.** At most one scene per chapter, 80–200 words. Use her where an abstract choice changes daily life: channels, paper, identity, power, payments.
- **Respect.** She is capable and practical. Her difficulties come from distance, cost and paper, never from ignorance.

## 6. Lists, tables and prose

- **Reasons are prose.** Write reasons, trade-offs and arguments as sentences. "Because", "so", "but" and "therefore" carry the logic, and a bullet list hides it.
- **Bullets are for parallel items** that a reader will scan: members of a group, steps, rules. Each list has a lead-in sentence that says why the items matter, and items are full sentences where they carry meaning.
- **Tables are for comparison and reference** (targets, owners, milestones). Every table is introduced by a sentence that tells the reader what to look for in it, and is followed by one or two sentences that draw the conclusion.
- **No section is only a list or only a table.** Every section has at least one paragraph of explanation.

## 7. Words and terms

- **Method terms are explained in the text** the first time they appear in each chapter, not only in the glossary: canvas, block, status (known, assumed, decided, unknown), stage, phase, gate, floor, committed target, full potential, kill criterion, early warning, Platform Core, Platform Full.
- **Stages and phases are different things. Never mix them up.**
  - *Stages* (Diagnose, Design, Mobilize, Deliver, Embed) describe how the strategy itself matures and learns.
  - *Phases* (Foundation, Connect, Scale, Deepen, Consolidate) describe what the country does, and when, from 2027 to 2040.
- **Acronyms.** Spell each one out on first use in each chapter: "the telecom regulator (ARTEC)". Avoid any acronym that is used fewer than three times.
- **Words to avoid.** Hype and vague verbs: leverage, synergy, robust, world-class, cutting-edge, empower, unlock, drive (forward), deliver (when a plainer verb exists), facilitate, holistic, game-changer, transformational (as praise). Prefer what actually happens: build, pay, check, remove, connect.
- **Paper requirement**, not "administrative burden". **Service** in the strict sense defined in Chapter 5 (the three tests).

## 8. Voice and tone

- "We" means the authors of this strategy. "The Government", "the Authority" and the ministries are named in the third person.
- Respect past efforts. Earlier waves left real assets. Say why they stalled; do not blame people.
- **Be honest about uncertainty.** A clear "we do not know yet" is better than a confident guess. The status badges are part of the story, not footnotes.
- Neutral on partners: state the choice and the safeguards, invite challenge, and do not praise or criticise countries.
- Active voice, present tense for the strategy's proposals ("the Authority approves…"), future only for dated events.

## 9. Numbers

- Always give the unit, the year and the source: "about 36% of people had electricity in 2025 <<src-KEY>>".
- Round to what the source supports. Prefer "about one person in three" in running prose, and give the exact figure in tables.
- Use ISO dates in tables (2027-06-30) and plain dates in prose (30 June 2027).

## 10. Claim statuses in AsciiDoc

| Status | Rendering |
| --- | --- |
| known | plain text + citation (`[.status-known]#Known#` only where the status needs stressing, e.g. in tables) |
| assumed | `[.status-assumed]#Assumed#` before the sentence; name the owner if it matters |
| decided | `[.status-decided]#Decided#`, with a link to the decision in the register annex |
| unknown | `[.status-unknown]#Unknown#`, followed by "owner, due date" |

- Never put a badge in a heading. It clutters the table of contents.
- When a whole section rests on one critical status, use an admonition block (for example `[IMPORTANT]` for one of the two bets).

## 11. Structure and length

- Level-1 sections (`==`) are chapters, matching `outline.yml`. Go no deeper than `====`.
- Put any table of more than 15 rows in an annex.
- Diagrams come from `assets/diagrams/` (SVG) and are included with `image::`. Each has a caption and is referred to in the text.
- Target length, excluding annexes: 100–120 pages in total.

  | Chapter type | Words |
  | --- | --- |
  | Reading guide, executive summary | 1,200–1,800 |
  | Method chapter | 2,000–2,800 |
  | Diagnosis and choice chapters (current state, core choices, targets, operations) | 2,500–4,000 |
  | Other chapters | 1,800–2,800 |

## 12. Visual style

Colours and fonts are set in `assets/themes/ndts-theme.yml` and documented in `assets/themes/README.md`. Do not set colours or fonts inline in AsciiDoc: use roles (`journey`, `lead`, `status-*`), admonitions and example blocks, so the theme stays the single source of style.

## 13. Self-check before handing in a chapter

- [ ] Does the chapter open with the journey strip and its question, and close with *What this means*?
- [ ] Could a reader who skipped every earlier chapter follow it? Is every method term explained in place?
- [ ] Does every `decided` choice say *why*, and which alternative was set aside?
- [ ] Is any list doing the work of an argument? If so, rewrite it as prose.
- [ ] Does every number, name and date appear in `src/`? Is every `// src:` trace present?
- [ ] Is any persona sentence not backed by `src/narrative/persona.md`?
- [ ] Are statuses visible, with no badges in headings?
- [ ] Has the reader been given the cost of each choice, not only its benefit?
