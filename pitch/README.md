# Pitch kit

Based on release 0.1.0 · December 2026. The kit was added after that release, so it isn't in the `v0.1.0` tag.

An eight-slide deck for making the case, inside your organization, for a small post-quantum pilot on one service. It argues for ideas, not for CSA or this project: start now without panic, decide from evidence, and test one service. Present it as your own proposal. A December 2026 [joint statement](https://cloudsecurityalliance.org/accelerating-pqc), published by CSA and signed by dozens of organizations, calls for starting with one critical service within 30 days, and a pilot like this is one way to take that step.

- [Markdown deck](pitch.md): eight slides with speaker notes. This is the editable source. For your organization's own presentation, copy it into your own branding.
- [HTML deck](pitch.html): the same slides as CSA-branded 16:9 slides with the CSA logo, for CSA presentations only (see [Branding and rights](#branding-and-rights)). It is generated from `pitch.md`. Download the raw file and open it in a browser; GitHub's file viewer shows the source, not the slides. Use Previous/Next, the arrow keys, Page Up/Down or Home/End. "All slides" shows every slide on one page, and speaker notes expand under each slide. Printing gives one slide per 16:9 page, without the notes, which you can save as a PDF. This was tested in Chromium; browsers that ignore CSS page sizes, such as Safari before 18.2, may need the page size set by hand. Opening the deck needs no build, account or installation. The styles, fonts and logo need a network connection; the text is readable without them or without JavaScript. On a phone, the slides stack as cards.
- [Live demonstration](../examples/business-impact.md) and [evaluation checklist](../examples/evaluation.md): optionally show an AI assistant working through the example, not just the slides. Don't claim runtime validation or measured savings you haven't tested.
- [CSA publication history](../docs/csa-pqc-publications.md), [source guide](../docs/sources.md) and [current intelligence](../docs/intelligence.md): check claims and dates again before you present. The slides reflect December 2026.

## How to use the deck

The ask is a bounded pilot on one service, with an owner and people from both security and the business. Keep two distinctions clear: supporting stronger cryptography is not the same as enforcing it, and a technical count (handshakes, connections) is not the same as business impact. Use fictional or approved aggregate data in demonstrations, and don't share production data or disclose anything externally without authorization.

Know the limits before you present: the skill hasn't yet been reviewed by an independent cryptographer, and its behavior evaluation was a self-run review. See [what has been tested](../README.md#what-has-been-tested). The deck itself hasn't been tried with an audience yet.

`pitch.md` is the only source for slide text, speaker notes and slide links; the generator adds the footer, the credit line and the branding links. Don't edit `pitch.html` by hand: after changing `pitch.md`, run `python3 pitch/build_pitch.py` to regenerate it (Python 3, standard library only). `python3 pitch/build_pitch.py --check` reports whether `pitch.html` is out of date. The `<!-- slide: ... -->` comment under each slide heading sets the slide's label and background (`dark`, `light` or `gradient`); `cards="figures"` shows card titles as large figures.

## Branding and rights

The slide text and speaker notes in both files are original project content under [CC BY 4.0](../LICENSE); see [licensing](../licenses/LICENSING.md). The HTML deck's navigation script and the generator, `build_pitch.py`, are under the [MIT license](../licenses/LICENSE-CODE). Neither grants any right to CSA's name, marks or brand.

The HTML deck's look comes from the [CSA Component Library](https://github.com/CloudSecurityAlliance/CSA-Component-Library/tree/6ee60c57474807f5bb5abd5fb8b5f2293a510c7b), linked at a pinned commit through jsDelivr. Each slide shows the CSA logo, loaded from the same library: the white version on dark slides and the full-color version on light ones. No library code, logos, icons or illustrations are copied into this repository. The library is proprietary to CSA. Its [license](https://github.com/CloudSecurityAlliance/CSA-Component-Library/blob/6ee60c57474807f5bb5abd5fb8b5f2293a510c7b/LICENSE) allows its use by CSA staff, contractors and volunteers acting for CSA, and by others CSA has authorized in writing, and only for materials for CSA or uses CSA has approved in writing. So:

- **Presenting for CSA** as staff, a contractor or a volunteer acting for CSA, or with CSA's written approval for your use: you can use the HTML deck as it is.
- **Presenting for your own organization**, even if you're a CSA volunteer, without that approval: use `pitch.md` with your own branding, under CC BY 4.0. Don't reuse the CSA styling or logo, or present the deck as CSA's.

The fonts come from Adobe Fonts and Google Fonts (Red Hat Text) and stay under their providers' terms; no font files are copied here either.

Opening the HTML deck contacts jsDelivr, Adobe and Google for its stylesheets, logo and fonts, so they receive ordinary connection information such as your IP address. The navigation script doesn't collect or send anything, and nothing about your assessment is in the deck. Adobe Fonts may refuse to serve CSA's fonts outside CSA's own sites; the deck then falls back to other fonts.
