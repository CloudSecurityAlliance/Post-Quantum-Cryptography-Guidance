# Pitch kit

Based on release 0.1.0 · December 2026. The kit was added after that release, so it isn't in the `v0.1.0` tag.

An eight-slide deck for making the case, inside your organization, for a small post-quantum pilot on one service. [CSA's joint statement](https://cloudsecurityalliance.org/accelerating-pqc) asks organizations to start with one critical service within 30 days, and a pilot like this is one way to take that step.

- [Markdown deck](pitch.md): eight slides with speaker notes. This is the editable source. For your organization's own presentation, copy it into your own branding.
- [HTML deck](pitch.html): the same slides in CSA's styling, for CSA presentations only (see [Branding and rights](#branding-and-rights)). Download the raw file and open it in a browser; GitHub's file viewer shows the source, not the slides. Use Previous/Next, the arrow keys, Page Up/Down or Home/End. "All slides" shows every slide on one page, and speaker notes expand under each slide. It needs no build, account or installation. The styles and fonts need a network connection; the text is readable without them or without JavaScript.
- [Live demonstration](../examples/business-impact.md) and [evaluation checklist](../examples/evaluation.md): show the skill working, not just the slides. Don't claim runtime validation or measured savings you haven't tested.
- [CSA publication history](../docs/csa-pqc-publications.md), [source guide](../docs/sources.md) and [current intelligence](../docs/intelligence.md): check claims and dates again before you present. The slides reflect December 2026.

## How to use the deck

The ask is a bounded pilot on one service, with an owner and people from both security and the business. Keep two distinctions clear: supporting stronger cryptography is not the same as enforcing it, and a technical count (handshakes, connections) is not the same as business impact. Use fictional or approved aggregate data in demonstrations, and don't share production data or disclose anything externally without authorization.

Know the limits before you present: the skill hasn't yet been reviewed by an independent cryptographer, and its behavior evaluation was a self-run review. See [what has been tested](../README.md#what-has-been-tested). The deck itself hasn't been tried with an audience yet.

`pitch.md` is the source. When a slide changes, change `pitch.html` to match, including the speaker notes and links.

## Branding and rights

The slide text and speaker notes in both files are original project content under [CC BY 4.0](../LICENSE); see [licensing](../licenses/LICENSING.md). The HTML deck's navigation script is under the [MIT license](../licenses/LICENSE-CODE). Neither grants any right to CSA's name, marks or brand.

The HTML deck's look comes from the [CSA Component Library](https://github.com/CloudSecurityAlliance/CSA-Component-Library/tree/6ee60c57474807f5bb5abd5fb8b5f2293a510c7b), linked at a pinned commit through jsDelivr, with fonts from Adobe Fonts and Google Fonts. No library code, logos, icons, illustrations or font files are copied into this repository. The library is proprietary to CSA, and its [license](https://github.com/CloudSecurityAlliance/CSA-Component-Library/blob/6ee60c57474807f5bb5abd5fb8b5f2293a510c7b/LICENSE) allows its use only for materials made for CSA, by CSA staff or volunteers acting for CSA, or by others CSA has authorized in writing. So:

- **Presenting for CSA**, as staff or a volunteer acting for CSA, or with CSA's written authorization: you can use the HTML deck as it is.
- **Presenting for your own organization**, even if you're a CSA volunteer: use `pitch.md` with your own branding, under CC BY 4.0. Don't reuse the CSA styling or present the deck as CSA's.

Opening the HTML deck contacts jsDelivr, Adobe and Google for its stylesheets and fonts, so they receive ordinary connection information such as your IP address. The navigation script doesn't collect or send anything, and nothing about your assessment is in the deck. Adobe Fonts may refuse to serve the CSA fonts outside CSA's own sites; the deck then falls back to local fonts.
