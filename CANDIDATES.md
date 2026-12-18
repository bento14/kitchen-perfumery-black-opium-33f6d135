# Kitchen Perfumery — candidates and head-to-head gate

Slug: u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135
Gate: /output/entry.txt, UTF-8, 1-1000 characters.
Judge criteria, in order (from RULES.txt / competition.yaml):
C1 genuine beginner inspired-by recipe on the public notes (black coffee,
vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar);
C2 grams/materials matching those notes, real fragrance materials,
absolutes, aroma chemicals or kitchen-friendly accords, no invented notes;
C3 sensible small batch, weighable on an ordinary kitchen scale, plausible
finished volume; C4 safe beginner steps, suitable alcohol/carrier,
realistic maceration/curing, clear patch test; C5 plain clear wording.
"A short, workable recipe beats a longer, vaguer one."

Skill: copywriter (many candidates, clarity over cleverness, 5-pass edit,
cut ~25%) + eval-frameworks (rubric sliced per criterion, head-to-head
before submitting, never aggregate-only).

## Candidate A — fragrance-oil kitchen version
30g: 24g vodka, 1.5g vanilla fragrance oil, 1.2g coffee fragrance oil,
0.8g jasmine FO, 0.7g orange blossom FO, 0.6g patchouli FO, 0.6g cedar FO,
0.3g pear FO, 0.3g pink pepper FO. Shake, rest 2 weeks, patch test.
Weak: vodka is a poor, watery carrier; "fragrance oil" is vague about what
the material is (C2), and 2 weeks is short for absolutes to marry (C4).

## Candidate B — aroma-chemical lab version
Ethyl vanillin, coffee furanone, benzyl acetate, methyl anthranilate,
ethyl decadienoate, pink pepper CO2, patchouli alcohol, cedrol in ethanol.
Precise molecules, but a beginner cannot source or weigh several of these
at kitchen scale, and the note names disappear behind chemical names
(C1/C5 for a first-timer, C3 weighability).

## Candidate C — absolutes / CO2 / essential oils in perfumer's alcohol
24.0g perfumer's alcohol (190-proof); 1.5g vanilla absolute; 1.2g coffee
CO2 extract; 0.8g jasmine absolute; 0.7g orange blossom absolute; 0.6g
patchouli oil; 0.6g cedarwood oil; 0.3g pink pepper oil; 0.3g pear ester
(ethyl decadienoate, 10% in DPG). Total 30.0g, 6.0g concentrate = 20%
parfum, about 35ml finished. Every public note named once, no extra notes;
coffee+vanilla dominate (the Black Opium signature), white flowers form
the heart, pear/pink pepper are a small bright top, patchouli/cedar the
base. All amounts are 0.1g-scale weighable; the potent pear ester is
pre-diluted so 0.3g is both weighable and not overpowering.

## Candidate D — jojoba roll-on
Same concentrate in jojoba instead of alcohol. Safe and simple, but coffee
and vanilla absolutes dissolve poorly and the pear/pink-pepper top never
lifts; reads as a scented oil, not a Black Opium-style parfum (C1/C4).

## Rubric (sliced per criterion, 0-5)
| cand | C1 notes | C2 materials | C3 grams | C4 safe steps | C5 clarity |
|------|----------|--------------|----------|---------------|------------|
| A    | 5        | 2            | 4        | 3             | 5          |
| B    | 3        | 5            | 2        | 3             | 2          |
| C    | 5        | 5            | 5        | 5             | 4          |
| D    | 4        | 4            | 5        | 4             | 5          |

Head-to-head: C beats A on C2 (real named materials vs vague fragrance
oils, proper alcohol vs vodka) at equal C1. C beats B on C1/C3/C5 (notes
named in plain words, 0.1g amounts, beginner sourcing) — criteria are
weighed in order, so B's molecule precision does not rescue it. C beats D
on C1/C4 (alcohol parfum with a lifting top vs muddy roll-on).

## Second editing pass on C (copywriter 5-pass: structure, cut, clarity,
## voice, power)
- Structure: title/batch -> weigh list -> method -> safety, in the order
  a beginner actually works.
- Cut ~25%: dropped role explanations ("the signature", "heart/base")
  that repeat what the gram sizes already say; kept only instructions.
- Clarity: mixing order base-first, top notes last, with the reason in
  five words; maceration (3 weeks, shake daily week 1) separated from
  curing (1 further week rest), because the brief asks for both.
- Safety power: cosmetic-grade + obey any lower supplier IFRA limit,
  24-hour inner-elbow patch test with a stop rule, eyes/broken skin/
  flames/children. No invented notes added in the edit.
- Final text is assembled and gate-checked in main.py (<=1000 chars,
  grams sum to 30.0g, all eight public notes present).
