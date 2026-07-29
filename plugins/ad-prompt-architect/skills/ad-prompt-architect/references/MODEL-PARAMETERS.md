# Model Parameters

Parameters go last, after all descriptive text. Syntax differs by model. Version numbers and defaults change often, so treat specific values as a starting point and verify against current documentation for production work.

---

## 1. Midjourney

The default target. Parameters use a double hyphen.

| Parameter | Range | Effect |
|---|---|---|
| `--ar w:h` | any | Aspect ratio. See PLACEMENT-SPECS.md |
| `--s n` | 0 to 1000 | Stylization. How much the model art-directs over your instruction |
| `--chaos n` | 0 to 100 | Variation between the images in one grid |
| `--weird n` | 0 to 3000 | Unconventional aesthetics. Rarely wanted in ad work |
| `--no x` | terms | Negative prompt. `--no text, logo, hands` |
| `--style raw` | flag | Reduces the default aesthetic opinion. Strong for product realism |
| `--seed n` | integer | Reproducibility across generations |
| `--sref url` | image | Style reference. The main tool for campaign consistency |
| `--cref url` | image | Character reference, for consistent people |
| `--iw n` | 0 to 3 | Image prompt weight relative to text |
| `--tile` | flag | Output that repeats without a visible seam, for patterns and backgrounds |
| `--q n` | 0.25 to 2 | Render effort. Higher costs more time |

### Stylization guidance for advertising

`--s` is the parameter that matters most and the one most often left at default.

| Value | Use for |
|---|---|
| `0 to 50` | Maximum literal obedience. Technical product shots, marketplace images, anything where the product must match a spec |
| `100 to 250` | The working range for commercial product work. Enough polish, still faithful |
| `250 to 500` | Editorial, lifestyle, brand imagery where art direction helps |
| `500 to 1000` | Abstract backgrounds, conceptual, pattern work. The model takes over |

Default is 100. When a render ignores your composition instructions, lowering `--s` is usually a better first move than rewriting the prompt.

`--style raw` plus a low `--s` is the combination for faithful product rendering. The default aesthetic tends to add drama that fights a clean commercial brief.

## 2. DALL-E and GPT image models

No parameter flags. Size is chosen in the interface or the API call rather than in the prompt string.

Implications for prompt construction:

- Express aspect ratio in the request, not the prompt: square, portrait, or landscape.
- Express composition in words. `leave the upper half of the frame empty` works well, since these models follow instructions more literally than Midjourney.
- Negative instructions in plain language work. `no text anywhere in the image`.
- Stronger at short rendered text than Midjourney. Still not typesetting, still not reliable enough to promise.
- Tends to obey a long, specific prompt better than a terse one, which is the reverse of Midjourney's behavior.

## 3. Stable Diffusion and Flux

Depends heavily on the interface. Common controls:

| Control | Effect |
|---|---|
| Negative prompt | A separate field, not inline. Put `text, watermark, logo, extra fingers, blurry` here |
| CFG scale | Roughly 1 to 20. How strictly to follow the prompt. 6 to 9 is a common working range |
| Steps | Sampling iterations. Diminishing returns past roughly 30 to 50 |
| Sampler | Affects texture and convergence |
| Seed | Reproducibility |
| Width and height | Set directly in pixels rather than as a ratio |
| ControlNet | Structural conditioning from a reference image. The strongest tool for matching an exact product shape or layout |

Weighted terms are supported in most interfaces: `(condensation:1.3)` raises emphasis, `(background:0.7)` lowers it. Useful when one element keeps getting ignored.

For advertising specifically, ControlNet with a depth or edge map from a real product photograph is the most reliable path to a render that matches an actual product.

## 4. Ideogram

Built with text rendering as a focus. The one to reach for when generated type is genuinely unavoidable.

- Put the intended string in quotes in the prompt.
- Keep it short. Reliability still falls off with length.
- Still verify every render. Better odds is not a guarantee.

Even here, the empty-plate-plus-real-typography workflow from FAILURE-MODES.md § 1 produces a better asset. Ideogram lowers the failure rate, it does not make generated text editable, on-brand, or legally reviewable.

## 5. Translating a prompt between models

The eight slots survive. The parameters do not.

| From Midjourney | To DALL-E or GPT | To Stable Diffusion or Flux |
|---|---|---|
| `--ar 4:5` | Request portrait size | Set width and height |
| `--s 150` | Omit. Adjust with descriptive language | CFG scale around 7 |
| `--style raw` | Add `photographic, minimal stylization` | Use a photographic checkpoint |
| `--no text, logo` | `no text or logos anywhere` in the prompt | Negative prompt field |
| `--sref` | Not available. Describe the style explicitly | IP-Adapter or a LoRA |
| `--seed` | Not exposed | Seed field |

When asked for a prompt without a stated model, write it for Midjourney and add one line noting what changes elsewhere.
