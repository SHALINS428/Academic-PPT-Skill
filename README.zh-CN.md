# Academic PPT

[English](README.md)

一个 Codex Skill，支持论文精读汇报和学位答辩。用 `$academic-ppt` 调用，说明材料、听众和时间即可。选择流程的依据是这次要向听众讲清的内容。

## 论文精读与组会汇报

> 用论文汇报ppt模板，把这篇论文讲给没读过它的同学，准备 20 分钟的组会汇报。先生成深度讲解，再按讲解逻辑制作 PPT。

1. 结合论文原文和可用的相关讨论，生成或完善 `论文简称_论文深度讲解.md`。讲清研究困难、技术路线、操作为何可能起效、实验能证明什么和方法局限。
2. [从讲解文件提炼主线](skill/academic-ppt/references/paper/story.md)，决定哪些内容展开、放入备注或省略。按理解顺序规划每页的判断、证据和过渡。
3. 制作可编辑的演示文稿。优先遵从用户明确要求和[排版约束](skill/academic-ppt/references/paper/layout.md)，参考所给模板中兼容的部分。无模板时按文字规范重建。原图、公式和实验结果配就近解释，出处放备注，按讲解顺序单击淡入。
4. 对照讲解与证据复核。可用 [只读检查工具](skill/academic-ppt/references/paper/review.md) 提示页码、备注、配色和动画问题，内容和实际放映效果另行检查。

论文流程由 Codex 按 [Skill 说明](skill/academic-ppt/SKILL.md) 执行，支持局部修订，无需历史 PPT 或个人素材。详细规则见 [方法与公式](skill/academic-ppt/references/paper/method.md)、[实验与局限](skill/academic-ppt/references/paper/evidence.md)、[动画与讲稿](skill/academic-ppt/references/paper/delivery.md)。

## 毕业答辩与项目汇报

> 用我的学位论文和实验截图制作答辩 PPT，突出本人工作、创新贡献和验证依据。

原有 `run_pipeline.py` 命令用于答辩流程，提供可编辑 PPTX、可重建的 JavaScript 源码、生成计划和来源清单。启用完整校验时另有渲染预览及字体、溢出检查。下文的自动安装、生成和校验说明适用于这条命令。

## 支持输入

- `.doc`
- `.docx`
- `.pdf`
- `.md`
- `.pptx`
- 图片：`.png`、`.jpg`、`.jpeg`、`.svg`、`.webp`

输入可以是单个文件、多个文件，或一个混合材料文件夹。

## 答辩生成器特点

- 按学位论文内容规划答辩叙事
- 使用 JavaScript 生成可编辑 PowerPoint
- 强调学生本人工作、方法、证据链和创新点
- 优先复用论文原图、截图和已有材料
- 首次运行自动补齐 Python、Node 依赖
- 完整校验按需引导 LibreOffice、Poppler，并为字体检测提供 Python 兜底
- 交付前执行渲染、溢出和字体校验
- 可回溯到原始来源文件

## 插件特性

- 仓库根目录已经包含 `.codex-plugin/plugin.json`
- 插件首次运行会自动补齐本地 Python 和 Node 依赖
- 完整校验会把支持的平台工具下载到 `skill/academic-ppt/.runtime/tools`
- `fontconfig/fc-list` 不可用时，字体检测使用 `fontTools` 扫描本机字体文件
- 插件只负责从本地材料生成学术 PPT，不包含外部图表编辑工作流
- 需要流程、架构或路线视觉时，只在插件内部复用已有素材和 PPT 原生布局

## 部署摘要

| 模式 | 结果 | 必要工具 |
| --- | --- | --- |
| 最小运行 | 生成 PPT，但不做完整校验 | Python、Node.js |
| 完整校验 | 生成 PPT，并完成渲染、图像、字体检查 | Python、Node.js；LibreOffice/Poppler 按需引导；fontconfig 或 Python 字体兜底 |

完整部署说明见：

- [DEPLOYMENT.md](DEPLOYMENT.md)
- [DEPLOYMENT.zh-CN.md](DEPLOYMENT.zh-CN.md)

## 仓库结构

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

## 答辩生成器示例

下面这张图是基于本地研究论文 `TwiBot-20.pdf` 生成的公开示例预览图，原始论文文件本身不包含在仓库里。

![Example montage](examples/twibot20/montage.png)

示例说明见 [examples/twibot20/README.md](examples/twibot20/README.md)。

## 补充文档

- [skill/academic-ppt/SKILL.md](skill/academic-ppt/SKILL.md)
- [skill/academic-ppt/references/workflow.md](skill/academic-ppt/references/workflow.md)
- [REPOSITORY_FOOTPRINT.md](REPOSITORY_FOOTPRINT.md)
- [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)

## 开源参考

当前已注明的参考项目：

- [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master)
- [op7418/guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill)
- [gitbrent/PptxGenJS](https://github.com/gitbrent/PptxGenJS)

## 许可协议

本仓库采用 MIT License，见 [LICENSE](LICENSE)。
