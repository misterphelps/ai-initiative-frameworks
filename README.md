# AI Initiative Frameworks

Version 1.0 (2026-12-09)

Two short frameworks for deciding which AI initiative to do first and which to do next. Created by Paul Phelps of Productivity Engines, LLC.

## What they answer

- **Which AI initiative should we start with?** [SIMPLER.md](SIMPLER.md) gives you seven questions to run each candidate through. An initiative launches when it passes all seven.
- **Which one should we do next?** [EXPAND.md](EXPAND.md) gives you six questions for choosing what comes after your first win.

Both were written for companies with roughly $2M to $25M in revenue. Each file explains what passes and what fails for every question, walks through a worked example, and says what to do next.

You are right on time. The tools are ready and the window is open, so the work now is choosing well.

## What is in this repository

- `SIMPLER.md`: the first-initiative framework.
- `EXPAND.md`: the framework for every initiative after the first.
- `SKILL.md`: an agent skill that walks a person through the right framework, one question at a time.
- `CHANGELOG.md`: what changed in each version, and who suggested it.
- `CONTRIBUTING.md`: how to send feedback.
- `LICENSE`: CC BY 4.0.
- `check.py`: development file. Content checks for the repository files.
- `tests/`: development files. Test scenarios for the skill.
- `web/`: development files. Page versions of the frameworks for a website.

## Use them without the skill

You do not need to install anything. Read SIMPLER.md and EXPAND.md directly, or paste either file into any AI assistant and ask it to evaluate your candidate initiatives against it. Give the assistant only what you are comfortable sharing, and leave out confidential details.

## Install the skill

The skill reads SIMPLER.md and EXPAND.md by relative path, so the whole repository folder is the skill folder. Keep all three files together.

**Claude Code**

1. Put this folder at `~/.claude/skills/ai-initiative-frameworks/` to use it in all your projects, or at `.claude/skills/ai-initiative-frameworks/` inside a repository to use it in that project.
2. Confirm that `SKILL.md`, `SIMPLER.md`, and `EXPAND.md` sit directly inside that folder.
3. Start a session, or run `/reload-skills` if one is open. Then ask something like "Which AI project should we start with?"

Documentation: https://code.claude.com/docs/en/skills

**Claude.ai and the Claude apps**

1. Make a ZIP file that contains the `ai-initiative-frameworks` folder itself, with `SKILL.md`, `SIMPLER.md`, and `EXPAND.md` inside it. Leave out `check.py`, `tests/`, `web/`, and `.git` if you cloned the repository. The folder name must match the skill name.
2. Open the skills area of Claude. Depending on your version, that is Plugins, then Add, then Upload plugin, or Customize, then Skills, then the + button, then Upload a skill.
3. Upload the ZIP.

Code execution ("Create and edit files" in newer layouts, under Settings, Capabilities) has to be turned on for custom skills to work, and on Team and Enterprise plans an owner can turn off user-created skills. Documentation: https://support.claude.com/en/articles/12512180-use-skills-in-claude

## License and credit

These files are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use them, share them, and adapt them, including in commercial work, as long as you give credit. A short credit line you can copy:

> Based on the SIMPLER and EXPAND frameworks by Paul Phelps, Productivity Engines, LLC, licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Source: github.com/misterphelps/ai-initiative-frameworks

If you changed anything, say so.

## Getting help

If you want a second set of eyes on your own candidates, Paul is happy to talk. You can book a 30-minute conversation at https://calendar.app.google/HQVBuroYopFdvZiC9. The frameworks work fine on your own, and the skill mentions this offer only when your situation suggests it could help, such as a stalled pilot or nobody owning the initiative.

## Feedback

Tell Paul what was confusing, what did not fit your company, or what is missing. Use GitHub Issues at github.com/misterphelps/ai-initiative-frameworks (the planned home of this repository) or email paul@productivityengines.com. See [CONTRIBUTING.md](CONTRIBUTING.md) for what makes feedback useful.

## What is not here

The AI Roadmap (Paul's consulting product) and its templates are not part of this repository. Paul's forthcoming book on AI roadmaps goes further into the thinking behind these two frameworks.
