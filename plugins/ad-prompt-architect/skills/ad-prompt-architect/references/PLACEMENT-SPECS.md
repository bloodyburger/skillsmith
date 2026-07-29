# Placement Specs

The placement sets the aspect ratio, the subject scale, and where the negative space goes. Establish it before writing the prompt.

Platform specs change. Treat the ratios here as stable and verify pixel dimensions and safe-zone sizes against the platform's current ad spec before a paid campaign ships.

---

## 1. Social placements

| Placement | Ratio | Prompt parameter | Notes |
|---|---|---|---|
| Instagram feed, square | 1:1 | `--ar 1:1` | Safe default. Crops well from 4:5 |
| Instagram feed, portrait | 4:5 | `--ar 4:5` | Tallest the feed allows. Most screen area per impression |
| Instagram or TikTok story, Reels | 9:16 | `--ar 9:16` | Full screen. Heavy UI overlay, see safe zones below |
| Facebook feed | 1:1 or 4:5 | `--ar 1:1` | Same creative as Instagram feed in most cases |
| LinkedIn feed | 1.91:1 or 1:1 | `--ar 1.91:1` | Wide banner reads as corporate. Square gets more height |
| X post image | 16:9 | `--ar 16:9` | Cropped to roughly 2:1 in timeline preview. Keep the subject centered |
| Pinterest | 2:3 | `--ar 2:3` | Tall performs. 1:2 also allowed but risks truncation |
| YouTube thumbnail | 16:9 | `--ar 16:9` | Must read at 168px wide. Subject large, background simple |

### Story and Reels safe zones

The tallest and the most misused format. The platform UI covers the top and bottom of a 9:16 frame.

- Top: roughly the first 14 percent holds the profile row and progress bars
- Bottom: roughly the last 20 percent holds the caption, CTA, and interaction buttons
- Usable center band: roughly the middle two thirds

Prompt implication: put the subject and any copy space in the middle band. A composition that centers the product vertically in a 9:16 frame is correct. One that fills the frame edge to edge loses its top and bottom to UI.

Phrase it as `subject centered vertically, uncluttered bands at the top and bottom of frame`.

## 2. Display and web

| Placement | Ratio | Prompt parameter | Notes |
|---|---|---|---|
| Leaderboard 728x90 | 8:1 | `--ar 8:1` | Extreme. Generate wider at 4:1 and crop, most models degrade past 4:1 |
| Medium rectangle 300x250 | 6:5 | `--ar 6:5` | Close to square. Very small, so one subject only |
| Wide skyscraper 160x600 | 4:15 | `--ar 1:3` then crop | Generate at 1:3 and extend. Direct 4:15 is unreliable |
| Billboard web banner 970x250 | 4:1 | `--ar 4:1` | Panoramic. Subject on one third, copy on the other two |
| Website hero | 16:9 or 21:9 | `--ar 16:9` | Plan for the mobile crop, which is usually center-square |

**Extreme ratios degrade.** Most current models are trained on ratios near square and lose coherence past roughly 3:1. For anything wider or taller, generate at a moderate ratio with the composition biased correctly, then extend or crop in post. Generating a native 8:1 usually returns a duplicated or smeared subject.

## 3. Out of home

| Placement | Ratio | Prompt parameter | Notes |
|---|---|---|---|
| Digital billboard, landscape | 16:9 | `--ar 16:9` | Common digital OOH standard |
| Bulletin, classic highway | roughly 2.4:1 | `--ar 12:5` | Viewed at distance and speed |
| Six sheet, transit shelter | roughly 2:3 | `--ar 2:3` | Pedestrian distance, more detail tolerated |
| Transit card, interior | roughly 4:1 | `--ar 4:1` | Read while seated, close, so text can be longer |

**Highway rules of thumb.** Viewers get two to three seconds. One subject, one claim, extreme contrast between subject and background, no fine detail. Prompt for `bold simple composition, single subject, high contrast, minimal background detail`. Anything textured or busy disappears at distance.

## 4. Print

| Placement | Ratio | Prompt parameter | Notes |
|---|---|---|---|
| Magazine full page, US letter | roughly 17:22 | `--ar 17:22` | Add bleed in layout, not in the prompt |
| Magazine full page, A4 | roughly 1:1.41 | `--ar 5:7` | Close enough, crop in layout |
| Half page horizontal | roughly 17:11 | `--ar 3:2` | |
| Poster, A2 or A1 | roughly 1:1.41 | `--ar 5:7` | Same ratio family as A4 |

**Resolution matters here and nowhere else.** Print wants 300 DPI. A full page at 300 DPI is roughly 2550x3300 pixels, above what most models output natively. Plan an upscale pass. Do not put `4k` or `8k` in the prompt, they do nothing. Use the model's upscaler or a dedicated one.

## 5. E-commerce

| Placement | Ratio | Notes |
|---|---|---|
| Marketplace primary image | 1:1 | Most marketplaces require a plain white background and a minimum product fill percentage. Check the specific policy |
| Marketplace secondary | 1:1 | Lifestyle and detail shots allowed here |
| Product detail page hero | 4:5 or 1:1 | |
| Category tile | 1:1 | Reads at roughly 200px. Single subject |

Marketplace primary images usually have hard rules: pure white background, no added text, no props, product filling a minimum share of the frame. Prompt `on a pure white seamless background, product filling 85 percent of frame, no props, no text, no shadow gradient`. Confirm the current policy for the specific marketplace before shipping.

---

## Choosing when the user has not

If the placement is not stated, infer from the claim and say what you inferred.

| Claim shape | Default placement |
|---|---|
| Impulse, visual, consumer product | Instagram 4:5 |
| Demonstration, product in use | 9:16 story |
| Considered purchase, B2B | LinkedIn 1.91:1 |
| Brand or awareness, no offer | 16:9 |
| Catalog or listing | 1:1 white background |

## Cross-placement rule

When one concept runs across placements, subject, lighting, and grade stay locked. Only three things change: aspect ratio, subject scale within the frame, and which side the negative space sits on. Changing lighting between placements breaks the campaign's visual consistency and is the most common mistake in adapting creative.

A concept that only works at one ratio is not a campaign, it is a single asset. Say so when it happens rather than forcing a bad crop.
