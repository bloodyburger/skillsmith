# Commercial Safety

Constraints that apply to a paid advertisement and not to a personal image. Raise these as flags on the output. This is practical guidance for briefing, not legal advice, and it does not replace review by whoever clears your campaigns.

Load whenever the work will run as a paid ad, or involves people, brands, comparisons, or a regulated category.

---

## 1. Rights in the output

Whether AI-generated images can be owned, and by whom, varies by jurisdiction and is still moving. Two practical consequences hold regardless:

- **Purely AI-generated images may not attract copyright protection in some jurisdictions**, which means a competitor may be able to reuse your hero image. If an asset is central to a campaign's identity, treat that as a risk and consider a photographed or heavily reworked version.
- **The generator's terms of service govern your commercial use.** Different services grant different rights, and several tie commercial usage to a paid tier. Check the current terms for the specific service and plan before a campaign ships.

Flag both when a user describes a flagship or long-running asset.

## 2. Trademarks and third-party brands

**Do not generate competitor logos, trademarks, or trade dress.** This includes:

- A recognizable competitor product in a comparison
- A real brand's packaging in the background of a scene
- A logo the model invented that closely resembles a real mark

The last one is easy to miss because nobody asked for it. Put `no branding, no logos, no text` in slot 2 of nearly every product prompt, then check the render. See FAILURE-MODES.md § 4.

**Comparative advertising is regulated**, and the rules differ by country. Naming or depicting a competitor invites a different level of scrutiny than talking about your own product. Route comparison claims to whoever reviews your advertising before generating creative around them.

**Real-world locations and buildings** can carry their own restrictions. Some landmarks and buildings have image rights or restrictions on commercial photography. Generic architecture avoids the question.

## 3. Artist styles

Do not prompt with a living artist's name to acquire their style. Two reasons, and the practical one is enough on its own.

The practical reason: it produces a weaker prompt. A name is a bundle of unstated qualities, and you get an average of what the model associates with it. Naming the qualities directly gives you control over each one. `high contrast ink linework, limited ochre and black palette, flat perspective` is more useful and more repeatable than any artist's name.

The other reason: style imitation of named living artists in commercial work is contested, and several services restrict it in their terms. It is not a fight worth having over an ad.

Historical movements and general aesthetics are fine. `art deco`, `bauhaus`, `mid-century modern`, `swiss international style`.

## 4. People in the frame

**Generated faces.** A synthetic person is generally safer than a real one, but verify the render does not closely resemble an identifiable individual. Resemblance to a real person can raise likeness and publicity-rights issues even when unintended.

**Never generate a real person.** No public figures, no celebrities, no employees, no customers, regardless of how the request is framed. Using a real person's likeness in advertising requires their permission, and that is a release the model cannot give you.

**Diversity in casting.** If the ad depicts people, be specific about who, rather than letting the model default. Unspecified prompts tend to reproduce whatever the training distribution favors, which produces campaigns that do not reflect the audience and occasionally produce a public problem.

**Disclosure.** Some jurisdictions and several platforms now require synthetic media in ads to be labeled. Requirements are expanding. Check the current rules for the markets you run in.

## 5. Regulated categories

These carry content rules that constrain the image itself, not only the copy. Flag them and recommend review before generating:

| Category | Common constraints |
|---|---|
| Alcohol | Restrictions on depicting consumption, drivers, and anyone who appears under the legal age |
| Tobacco and vaping | Heavily restricted or banned in many markets |
| Financial services | Rules against implying guaranteed returns, often mandatory risk disclosure with placement requirements |
| Health, pharma, supplements | Restrictions on depicting outcomes, before-and-after imagery, and implied claims |
| Children's products | Rules about who may be depicted and how the product may be presented |
| Gambling | Age restrictions, mandatory messaging, market-specific bans |
| Weight loss, cosmetics | Before-and-after imagery frequently restricted or requires substantiation |

**Practical rule:** an image can carry a claim as surely as a sentence. A finance ad showing an upward chart is making a claim. Treat visual claims as claims.

## 6. Product accuracy

**Do not depict a product doing something it does not do.** A generated render showing capacity, size, contents, or performance that the real product does not deliver is a misleading claim regardless of the disclaimer.

**Size and scale.** Generated images distort proportion easily. If the image implies a size, verify it against the real product.

**Food.** Rules on depicting food that differs from what is sold vary by market and are often strict. Generated food imagery is very easy to get wrong here.

Flag this whenever the prompt implies a measurable property.

## 7. Output checklist

Run before any generated image ships as a paid ad:

- [ ] No third-party logos, trademarks, or trade dress in frame
- [ ] No invented logo that resembles a real mark
- [ ] No identifiable real person
- [ ] No named living artist used as a style source
- [ ] Any rendered text checked character by character
- [ ] Depicted product properties match the real product
- [ ] Category-specific rules checked if regulated
- [ ] Service terms permit this commercial use on the current plan
- [ ] Synthetic media disclosure applied if required in the target markets
- [ ] Cleared by whoever reviews advertising in the organization

The last line is not a formality. Everything above narrows the risk. It does not remove the review.
