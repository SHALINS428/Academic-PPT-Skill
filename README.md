# Academic PPT

[中文说明](README.zh-CN.md)

One Codex skill for presenting a published paper or defending your own work. Invoke `$academic-ppt` with your materials, audience and time budget.

## Present a paper

> Prepare a 20-minute lab talk for readers new to this paper. Write the explanation first, then build editable slides around the argument.

1. Read the source and relevant feedback. Write or update a standalone Markdown explanation of the problem, mechanism, evidence and limits.
2. [Choose a narrative](skill/academic-ppt/references/paper/story.md) from that explanation. Map each slide to a claim, its supporting figure or formula and the transition it enables. Keep extended derivations in the explanation or notes.
3. Build the deck. Explicit requests take priority, followed by the paper presentation rules, compatible template elements and the [default layout](skill/academic-ppt/references/paper/layout.md). No previous presentation is required.
4. Review the evidence, slide readability and click order. The [read-only checker](skill/academic-ppt/references/paper/review.md) flags common structural issues for review.

Codex follows the [skill instructions](skill/academic-ppt/SKILL.md) for this workflow. The guides for [methods](skill/academic-ppt/references/paper/method.md), [experiments and limitations](skill/academic-ppt/references/paper/evidence.md) and [animation and notes](skill/academic-ppt/references/paper/delivery.md) include Chinese examples. Ask for the presentation in your preferred language.

## Defend a thesis or present a project

> Build an editable defense deck from my thesis and figures. Emphasize my contribution, its validation and its limits.

The existing `run_pipeline.py` command handles defense decks. It produces an editable PPTX, rebuildable JavaScript, a slide plan and source manifest. Full validation adds rendered previews, overflow and font checks. The automatic setup and generator details below apply to this command.

## Supported Inputs

- `.doc`
- `.docx`
- `.pdf`
- `.md`
- `.pptx`
- images such as `.png`, `.jpg`, `.jpeg`, `.svg`, `.webp`

Inputs may be:

- a single file
- multiple files
- a mixed folder of thesis materials

## Defense generator features

- planning based on the source sections and figures
- editable PowerPoint output generated from JavaScript
- emphasis on the student's own work, method, evidence, and innovation points
- preference for thesis-native figures and screenshots when available
- validation before delivery
- explicit traceability back to source files
- first-run local dependency bootstrap for Python, Node, and validation tool packages

## Documentation Map

If you want:

- project overview: this file
- Chinese project overview: [README.zh-CN.md](README.zh-CN.md)
- deployment guide in English: [DEPLOYMENT.md](DEPLOYMENT.md)
- deployment guide in Chinese: [DEPLOYMENT.zh-CN.md](DEPLOYMENT.zh-CN.md)
- plugin behavior and internal workflow: [skill/academic-ppt/SKILL.md](skill/academic-ppt/SKILL.md)
- command-level workflow reference: [skill/academic-ppt/references/workflow.md](skill/academic-ppt/references/workflow.md)

## Deployment Summary

There are two practical deployment targets:

| Mode | What you get | Required tools |
| --- | --- | --- |
| Minimal run | Build the deck without full validation | Python, Node.js |
| Full validation | Build and validate rendering, images, and fonts | Python, Node.js; LibreOffice and Poppler are bootstrapped on demand where supported; fontconfig uses `fc-list` or Python fallback |

Python and Node dependencies are bootstrapped automatically by the plugin on first run. Full validation also bootstraps desktop validation tools into `skill/academic-ppt/.runtime/tools` when the platform manifest supports them.

For full setup instructions, use:

- [DEPLOYMENT.md](DEPLOYMENT.md)
- [DEPLOYMENT.zh-CN.md](DEPLOYMENT.zh-CN.md)

## Repository Layout

```text
academic-ppt-skills/
|- .codex-plugin/
|  `- plugin.json
|- README.md
|- README.zh-CN.md
|- DEPLOYMENT.md
|- DEPLOYMENT.zh-CN.md
|- LICENSE
|- THIRD_PARTY_NOTICES.md
|- examples/
|  `- twibot20/
`- skill/
   `- academic-ppt/
      |- SKILL.md
      |- package.json
      |- requirements.txt
      |- assets/
      |- references/
      `- scripts/
```

## Defense generator example

The image below is a public example preview generated from a local research paper (`TwiBot-20.pdf`). The source paper itself is not redistributed in this repository.

![Example montage](examples/twibot20/montage.png)

See [examples/twibot20/README.md](examples/twibot20/README.md) for the example context and validation notes.

## Additional Documentation

- [skill/academic-ppt/SKILL.md](skill/academic-ppt/SKILL.md)
- [skill/academic-ppt/references/workflow.md](skill/academic-ppt/references/workflow.md)
- [REPOSITORY_FOOTPRINT.md](REPOSITORY_FOOTPRINT.md)
- [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)

## Open-Source References

Referenced projects include:

- [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master)
- [op7418/guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill)
- [gitbrent/PptxGenJS](https://github.com/gitbrent/PptxGenJS)

## License

This repository is released under the MIT License. See [LICENSE](LICENSE).
