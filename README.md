# Academic PPT

[简体中文](README.zh-CN.md)

Academic PPT turns papers and research materials into editable PowerPoint slides for lab meetings and class presentations. It removes telltale signs of AI-generated writing and strengthens the logical flow of your presentation, making it especially useful for science and engineering.

## How to use

**First use only.** Send this request to Codex. Skip it if the skill is already installed.

```text
Please install this skill: https://github.com/SHALINS428/Academic-PPT-Skill/tree/main/skill/academic-ppt
```

**Create a talk.** Attach the paper or give Codex its local path. Mention your audience and time limit. Include a PowerPoint template if you have one.

```text
Use $academic-ppt to prepare a 20-minute lab talk for colleagues who haven't read this paper. Focus on the method, results and limitations.
```

## Example

Slide 7 of a talk on [OTPCL](https://doi.org/10.1145/3770855.3818069) groups the five modules in Figure 2 into three stages. It shows how the model turns initial predictions into pseudo-labels, then uses selected labels to revise the social graph and retrain.

![OTPCL method slide covering initial training, pseudo-label selection and graph neural network retraining](examples/otpcl/method.png)
