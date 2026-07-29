# Failure Modes

Symptom, mechanism, fix. Used by `/critique` and consulted whenever a prompt involves text, hands, logos, or reflective surfaces.

Some of these are not prompt problems. Saying so saves the user a dozen generations.

---

## 1. Text comes out garbled

**The most common failure in ad work, and the one people keep trying to prompt around.**

Symptom: the tagline renders as plausible-looking nonsense, letters are malformed, words are misspelled, or the same word appears twice.

Mechanism: image models generate pixels, not glyphs. Text is a learned visual texture rather than a symbolic system. Newer models handle short strings far better than older ones, but none of them are typesetting. Reliability drops sharply with string length, unusual fonts, small size, and any perspective on the surface.

Fix, in order of preference:

1. **Generate the plate empty, set the type in a design tool.** Prompt `no text, no lettering, no logo, blank surface`. This is how professionals do it. The output is editable, on-brand, correctly kerned, and legally reviewable. Nothing else comes close.
2. If text must be generated, keep it to one or two short words, state them in quotes, put them on a flat surface facing the camera, and expect to regenerate several times.
3. Use a model built for text if the composite workflow is genuinely unavailable. Ideogram and the newer GPT image models are meaningfully stronger at short strings than general-purpose models.

Never promise a user that a specific tagline will render correctly.

## 2. Product does not match the real product

Symptom: the shape, proportions, closure, or details are close but wrong. The bottle has the wrong cap. The box has four panels where yours has three.

Mechanism: the model is generating a plausible member of the product category, not your product. It has never seen yours.

Fix:

1. Use image reference. Midjourney's `--cref` and `--sref`, or an image prompt URL, or a model with reference conditioning. This is the only real fix.
2. Failing that, describe the distinguishing geometry explicitly in slot 2, and accept that it will be approximate.
3. For anything where the product must be exact, generate the environment and light, then composite the real product photograph. Say this plainly rather than burning generations.

Flag this in any prompt for an existing product where the user has not supplied a reference.

## 3. No room for the headline

Symptom: beautiful image, subject dead center, nowhere to put copy without covering it.

Mechanism: slot 4 was empty, so the model defaulted to centering the subject, which is what it was trained to consider a good photograph.

Fix: state negative space explicitly. `subject in the lower third, uncluttered negative space across the top half`. Use the word `negative space`, not `room for text`, because the word text invites the model to render text. See PROMPT-ANATOMY.md § 4.

## 4. Logos appear that you did not ask for

Symptom: a plausible-but-fake brand mark on the product, the packaging, or a background sign.

Mechanism: the training data is full of branded products, so branding is part of what the model thinks a product looks like.

Fix: `no branding, no logos, no text, unbranded packaging` in slot 2. This is reliable and should be in nearly every commercial product prompt. Check the render anyway. A generated mark that resembles a real trademark is a problem, see COMMERCIAL-SAFETY.md § 2.

## 5. Hands and interactions look wrong

Symptom: extra fingers, a grip that does not match the object, a hand fused to the product.

Mechanism: hands are high-variance, high-detail, and frequently occluded in training data. Hand-object interaction is harder still.

Fix:

1. Crop the hand. `hand entering from frame left, fingers out of frame` removes the hardest part.
2. Simplify the grip. A flat palm or a hand resting beside the product is far more reliable than a precise grasp.
3. Use gloves or sleeves if the context allows, which reduces the detail burden.
4. Generate several and select. This one still has a real failure rate.

## 6. Reflective and transparent surfaces break

Symptom: glass shows impossible reflections, chrome reflects a scene that is not there, liquid has no refraction or too much.

Mechanism: correct reflection requires modeling the environment, which the model is approximating rather than computing.

Fix: control the environment explicitly. `on a gradient grey seamless background, large softbox reflection visible on the surface, no environmental reflections`. Naming the reflection you want is more reliable than hoping for a plausible one. For chrome specifically, a gradient background and a single large soft source is the standard commercial setup and the one the model has seen most.

## 7. The render ignores part of the prompt

Symptom: a stated element is missing entirely, usually one from the end of a long prompt.

Mechanism: attention is finite and front-weighted. Long prompts dilute. Contradictory instructions get resolved arbitrarily.

Fix:

1. Shorten. Cut any slot that is not carrying a claim.
2. Move the ignored element earlier.
3. Check for contradictions. `wide angle` plus `tight product crop`, or `shallow depth of field` plus `everything in focus`, or `minimalist` plus six scene details.
4. On Midjourney, raise the weight of the critical phrase or lower `--s` so the model takes fewer liberties.

## 8. Style drifts across a set

Symptom: six images for one campaign that do not look like siblings.

Mechanism: independent generations sample independently. Lighting and grade vary even with identical prompts.

Fix:

1. Keep slots 5, 6, and 7 byte-identical across the set. Only slot 4 and the ratio should change.
2. Use a style reference. `--sref` with a fixed seed value locks the aesthetic across generations, which is the single most effective tool for campaign consistency.
3. Fix the seed where the model supports it.
4. Grade the final set together in post rather than relying on the model for consistency.

## 9. Output is too small for print

Symptom: the image is fine but pixelated at print size.

Mechanism: native output resolution is well below 300 DPI for a full page.

Fix: this is not a prompt problem. Do not add `4k`, `8k`, `high resolution`, or `ultra detailed`, none of which change output dimensions. Use the model's upscaler, then a dedicated upscaler if needed. Plan for it in the timeline. See PLACEMENT-SPECS.md § 4.

## 10. It looks like AI

Symptom: the client cannot say why, but it reads as generated.

Usual causes, in order of frequency:

1. **Over-lit.** Everything evenly bright with no shadow falloff. Real product photography has direction and shadow. Prompt a single dominant source.
2. **Too clean.** No dust, no wear, no asymmetry. Add `subtle imperfections, fine dust, slight asymmetry`.
3. **Over-stylized.** Stylization parameter too high, so the model art-directed over the brief. Lower `--s`, add `--style raw`.
4. **Impossible optics.** Shallow depth of field on a wide shot, or a macro that is sharp corner to corner. Match focal length to depth of field.
5. **Adjective soup.** Twelve style words averaging into a generic gloss. One choice per slot.
