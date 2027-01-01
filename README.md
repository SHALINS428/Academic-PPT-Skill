# Academic PPT

[简体中文](README.zh-CN.md)

Academic PPT is a Codex skill for paper presentations, lab meetings and thesis defenses. It turns research materials into an editable PowerPoint deck. For paper talks, it first writes an explanation, then plans the slides around the question, method and evidence. It replaces generic praise with concrete comparisons and states what the results support.

## How to use

Follow the [setup guide](DEPLOYMENT.md) once. In Codex, provide the paper or research materials, the audience and the time limit. You can include a PowerPoint template.

> Use $academic-ppt to prepare a 20-minute lab talk for colleagues who haven't read this paper. Write the explanation first. Use the original figures and key equations to explain the method, then show what the experiments establish and what remains uncertain.

## Example

Slide 7 of a talk on [OTPCL](https://doi.org/10.1145/3770855.3818069) groups the five modules in Figure 2 into three stages. It shows how the model turns initial predictions into pseudo-labels, then uses selected labels to revise the social graph and retrain.

![OTPCL method slide covering initial training, pseudo-label selection and graph neural network retraining](examples/otpcl/method.png)
