# NaikLabs skills

Instructions Claude can load, so every new project starts the same way.

| Skill | Use it when |
|---|---|
| [`project-naming`](project-naming/SKILL.md) | naming a new project, renaming one, or adding the NaikLabs signature |
| [`naiklabs-brand`](naiklabs-brand/SKILL.md) | designing something new in the NaikLabs look, or restyling something that exists |

[`DEPLOY.md`](../DEPLOY.md) covers putting a project on a naiklabs.dev subdomain.

## Install in Claude Code

```bash
git clone https://github.com/ADAS-Ash/naiklabs.git
mkdir -p ~/.claude/skills
cp -r naiklabs/skills/naiklabs-brand naiklabs/skills/project-naming ~/.claude/skills/
```

Run the last line again after pulling changes. It replaces any skill of the same name in that folder, so keep private notes somewhere else.

This repo is public, so the copies here leave out private details. When a rule changes, change it in [`brand/README.md`](../brand/README.md) and the skill together.
