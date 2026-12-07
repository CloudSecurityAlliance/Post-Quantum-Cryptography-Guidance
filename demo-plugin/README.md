# Claude Code plugin

This folder packages the [skill](../SKILLS.md) as a Claude Code plugin named `post-quantum-cryptography-guidance`, with one skill, `assess`. The skill body is identical to [SKILLS.md](../SKILLS.md); only the front matter differs.

To try it from a checkout of this repository, run `claude --plugin-dir ./demo-plugin` from the repository root, then invoke `/post-quantum-cryptography-guidance:assess`. The fictional [business-impact demonstration](../examples/business-impact.md) is a good first prompt. The plugin has no hooks, needs no credentials or remote services, and makes no changes by itself.

As of release 0.1.0 the plugin has not been tested in Claude Code; see [what has been tested](../README.md#what-has-been-tested). Report problems through [GitHub issues](https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/issues).
