# Skills and prompts

[SKILLS.md](../SKILLS.md) is the canonical user-facing skill. Paste the whole file into your chatbot; it includes raw GitHub resource links and access fallback instructions. [Raw text](https://raw.githubusercontent.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/main/SKILLS.md) can be pasted into a chatbot. If supporting resources cannot be retrieved, attach or paste them.

- [post-quantum-cryptography-guidance/SKILL.md](post-quantum-cryptography-guidance/SKILL.md): packaged Agent Skill, with the standard singular filename and YAML metadata.
- [prompts.md](prompts.md): short task-specific starting questions.

**In preparation for release 0.2.0** (on `main`, under [adversarial testing](../evaluation/README.md); not released):
- [pqc-start](pqc-start/SKILL.md): the entry skill. Finds the goal, writes a short brief and routes onward. It also works alone, pasted into any chatbot.
- [pqc-vendors](pqc-vendors/SKILL.md): questions for providers, and how to read their answers.
- [pqc-validate](pqc-validate/SKILL.md): checking a plan, a vendor answer or someone else's work.
- [pqc-inventory](pqc-inventory/SKILL.md): inventory and measurement.
- [pqc-where-to-start](pqc-where-to-start/SKILL.md): choosing a starting point.
- [pqc-plan](pqc-plan/SKILL.md): deadlines, owners, what "done" means, and trials.
- [pqc-data-exposure](pqc-data-exposure/SKILL.md): what could be recorded now and decrypted later.
- [shared/constraints.md](shared/constraints.md): the rules every skill carries.

`check_skills.py` checks budgets, the shared block and the identical `assess` bodies.
- [AGENTS.md](../AGENTS.md): instructions for agents working inside this repository, not the end-user skill.

Keep the packaged skill and [Claude Code plugin](../demo-plugin/README.md) bodies synchronized with root SKILLS.md, preserving their metadata. Run the [evaluation checklist](../examples/evaluation.md) after changes.
