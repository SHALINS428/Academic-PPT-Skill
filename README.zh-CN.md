# Academic PPT

[English](README.md)

Academic PPT 帮你把论文或研究材料做成可编辑的 PowerPoint，适用于组会、课程汇报和学位答辩。讲论文时，它会先写一份深度讲解，再据此安排每一页，用图表和数据说明方法为什么可能有效、实验能支持哪些结论。

## 如何使用

**首次使用**，把下面这句话发给 Codex。已经安装过就跳过这一步。

```text
请安装这个 Skill：https://github.com/SHALINS428/Academic-PPT-Skill/tree/main/skill/academic-ppt
```

**制作汇报**，在 Codex 中上传论文或提供本地文件路径，告诉它汇报对象和时长。有指定的 PPT 模板可以一起提供。

```text
用 $academic-ppt 把这篇论文做成 20 分钟的组会汇报。听众没读过原文，请重点讲清方法、实验结果和局限。
```

## 成果示例

[OTPCL 论文](https://doi.org/10.1145/3770855.3818069)汇报第 7 页将原文图 2 的五个模块归为三个阶段，说明模型如何从首次预测得到伪标签，并用筛选结果调整社交图、重新训练。

![OTPCL 技术路线，初步训练模型、生成并筛选伪标签、重新训练图神经网络](examples/otpcl/method.png)
