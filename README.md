# HPCG 的 SpMV 实验记录

本项目只测双精度矩阵向量乘法 y = Ax。三维网格的每一行都很短，把四次乘法放在同一行里做，还是同时算四行更合适？

在 Core Ultra 9 185H 上，96³、27 点模板的 16 线程参考实现用时 8.086 ms，行内 gather 用时 6.825 ms，跨行实现用时 1.562 ms。计入准备时间后，连续计算 100 次的整批加速比为 2.53×。当每行的对角值发生变化，跨行复用失效，行内 gather 在这组对照中更快。

![96³、27 点网格的线程数与单次耗时](figures/scaling.png)

- [六节报告正文](report.md) 和 [六页项目小结](SpMV.pptx)
- [数据字典](data/README.md)、[主测](data/main)、[复测](data/repeat) 与 [计入预处理的批量测试](data/reuse.csv)

- [代码、测试与运行入口](https://github.com/kris0717/hpcg/tree/master/spmv)
- [上游参考实现](https://github.com/hpcg-benchmark/hpcg/blob/114602d458d1034faa52b71e4c15aba9b3a17698/src/ComputeSPMV_ref.cpp)
- [输入与出处](sources.md)
- [实验记录](log.md)

- [上游 PR #88](https://github.com/hpcg-benchmark/hpcg/pull/88) 单独修正多重网格带宽模型中两项按行写回的计数。

安装 Matplotlib 和中文字体后，运行 `python plot.py` 可从主测汇总表重新生成 figures 下的图。实验及汇总的构建步骤见核心仓库。项目采用单人形式，AI 的使用范围与验证方法见报告第六节。
