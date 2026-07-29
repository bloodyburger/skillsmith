# Prompt Anatomy

The eight-slot grammar. Fill in order. Earlier tokens carry more weight in most diffusion and autoregressive image models, so the order is not cosmetic.

## Why slots

A prompt written as prose gives the model one blended instruction. A prompt written as ordered slots gives it a priority list, and gives you something you can change one piece at a time. When a render is wrong, a slotted prompt tells you which slot to edit. A prose prompt tells you nothing, so you rewrite the whole thing and change five variables at once.

---

## 1. Shot type and subject

Opens the prompt. Sets the image class before anything else.

Useful shot types for advertising:

| Type | Use for |
|---|---|
| `product photograph of` | Standard commercial product shot |
| `studio product shot of` | Isolated, controlled, catalog style |
| `lifestyle photograph of` | Product in use, human context |
| `flat lay of` | Overhead arrangement, multiple items |
| `macro photograph of` | Texture, material, detail claims |
| `editorial photograph of` | Magazine feel, more art direction |
| `3D render of` | Non-photographic, controlled surfaces |
| `mockup of` | Empty surface intended for compositing |

Name the subject concretely. `water bottle` is weaker than `insulated steel water bottle with a wide screw cap`.

## 2. Subject detail

Two to four details that carry the claim. Not a full description.

Choose details that do work. If the claim is durability, `scuffed edge, dented base` earns its place. If the claim is freshness, `beads of condensation` does. Detail that supports no claim is noise that competes for attention with the details that do.

Include `no branding, no text, no logo` when the real product's identity will be composited or when a generated fake logo would be a problem. This is the most reliably useful negative instruction in ad work.

## 3. Setting

Where the product sits. Three levels of commitment:

- **Seamless or void:** `on a seamless white background`, `on a matte grey sweep`. Maximum control, easiest to composite, most generic.
- **Surface and hint:** `on wet slate, soft forest bokeh behind`. A suggestion of context without a full scene. This is the workhorse for ads because it reads at thumbnail size and still leaves the subject dominant.
- **Full scene:** `on a kitchen counter, morning, someone's hand reaching in from frame left`. Most storytelling, most ways to go wrong, hardest to crop across placements.

Match commitment to placement. A full scene collapses at 1:1 thumbnail. A seamless void wastes a 9:16 story.

## 4. Composition and copy space

The ad-specific slot. Skip it and you get a centered subject with no room for a headline.

State three things:

**Where the subject sits.** `subject in lower third`, `product occupying right half`, `centered with wide margins`.

**Where the empty space is.** `generous empty sky above`, `clean negative space on the left third`, `uncluttered background across the top 40 percent`.

**What that space is for.** You do not put this in the prompt, but you decide it first. Headline needs more room than a logo. A price flag needs a corner. A legal disclaimer needs a bottom strip that is not busy.

Phrases that work:

- `negative space` (widely understood by current models)
- `copy space above the subject`
- `uncluttered upper third`
- `subject offset to the right, empty left`
- `wide margins, minimal composition`

Phrases that do not work reliably:

- `leave room for text` (models interpret this as a reason to add text)
- `space for headline` (same problem, the word headline invites rendered text)

Say `negative space` and `uncluttered`, never `room for text`.

## 5. Lighting

The slot that decides whether it looks commercial or amateur. Full vocabulary in STYLE-VOCABULARY.md § 1.

One choice, stated plainly. `soft diffused daylight from the left` beats `dramatic cinematic professional studio lighting`, which stacks four words that pull in different directions.

Match lighting to material:

| Material | Lighting that works |
|---|---|
| Matte, fabric, paper | Soft diffused, large source, gentle falloff |
| Glossy, glass, liquid | Large soft source plus a rim or edge light to define the silhouette |
| Metal, chrome | Controlled reflections, gradient background, avoid hard point sources |
| Food, fresh produce | Slightly hard backlight or side light for texture and translucency |
| Electronics, screens | Low key, soft key, screen glow as a practical source |

## 6. Lens and angle

Two decisions that most prompts skip and that do more for realism than any quality adjective.

**Focal length** implies distance and distortion:

| Focal length | Effect |
|---|---|
| `24mm` | Wide, environmental, edge distortion, product looks small in a big space |
| `35mm` | Loose documentary, lifestyle context |
| `50mm` | Neutral, close to human vision |
| `85mm` | Flattering compression, classic product and portrait choice |
| `100mm macro` | Detail, texture, very shallow focus |

**Angle** carries meaning:

| Angle | Reads as |
|---|---|
| `eye level` | Neutral, honest, catalog |
| `slight low angle` | Heroic, premium, dominant. Default for a hero product shot |
| `high angle` | Approachable, casual, diminishes the subject |
| `directly overhead` | Flat lay, arrangement, editorial |
| `three-quarter view` | Shows two faces of a package. Best for boxes and bottles |

Add depth of field deliberately. `shallow depth of field` isolates. `deep focus` keeps a scene readable. Shallow focus at thumbnail size can turn a background into mush, which is sometimes what you want and sometimes loses the context you paid for.

## 7. Finish and grade

Color and texture treatment. One or two terms.

- Grade: `warm grade`, `muted cool grade`, `high contrast`, `desaturated`, `natural color`
- Texture: `fine grain`, `clean digital`, `soft bloom`, `matte finish`
- Era, if relevant: `1970s film stock`, `early digital`, `contemporary commercial`

Keep this restrained. Grade is easy to apply in post and hard to undo in a render.

## 8. Parameters

Model-specific. See MODEL-PARAMETERS.md. Always last, always after all descriptive text.

---

## Worked example

Brief: insulated water bottle, claim is "keeps cold for 24 hours", running as an Instagram feed ad at 4:5, headline sits top.

Slot by slot:

1. `product photograph of a matte black insulated steel water bottle`
2. `heavy condensation beading on the surface, brushed steel cap, no branding, no text`
3. `standing on wet dark slate, blurred pine forest in the background`
4. `subject in the lower third, generous uncluttered negative space across the top half`
5. `overcast diffused daylight, subtle cool rim light from the left`
6. `85mm, slight low angle, shallow depth of field`
7. `muted cool grade, fine grain`
8. `--ar 4:5 --s 150 --style raw`

Assembled:

```
product photograph of a matte black insulated steel water bottle, heavy condensation beading on the surface, brushed steel cap, no branding, no text, standing on wet dark slate, blurred pine forest in the background, subject in the lower third, generous uncluttered negative space across the top half, overcast diffused daylight, subtle cool rim light from the left, 85mm, slight low angle, shallow depth of field, muted cool grade, fine grain --ar 4:5 --s 150 --style raw
```

Now every variant is a one-slot edit. Warmer campaign, change slot 7. Story placement, change slot 4 and the ratio in slot 8. More art direction, raise `--s`. That is the point of the grammar.
