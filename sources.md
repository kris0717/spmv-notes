# 输入、代码和资料

- 基准来自 [HPCG 3.1](https://github.com/hpcg-benchmark/hpcg/tree/114602d458d1034faa52b71e4c15aba9b3a17698)。源代码按上游 [BSD 3-Clause](https://github.com/hpcg-benchmark/hpcg/blob/114602d458d1034faa52b71e4c15aba9b3a17698/LICENSE) 提供，fork 保留了许可和版权文件。[HPCG 项目主页](https://www.hpcg-benchmark.org/) 列出完整基准的内核。本实验不运行整个共轭梯度求解器，不申报 HPCG 分数。
- [GenerateProblem_ref.cpp](https://github.com/hpcg-benchmark/hpcg/blob/114602d458d1034faa52b71e4c15aba9b3a17698/src/GenerateProblem_ref.cpp) 生成三维 27 点模板，中心值 26，邻点 −1。域外邻点不进入矩阵。单进程下 [SetupHalo_ref.cpp](https://github.com/hpcg-benchmark/hpcg/blob/114602d458d1034faa52b71e4c15aba9b3a17698/src/SetupHalo_ref.cpp) 复制全局列号到本地。
- 控制变量实验在同一个网格上按曼哈顿距离筛选邻点。距离不大于 1、2、3 分别得到 7、19、27 点模板。保留原对角元，这样比较中只改变邻接范围。7、19 点是实验变体。输入用代码生成，不需要下载或转发第三方矩阵。
- Roofline 模型参考 S. Williams、A. Waterman 和 D. Patterson 的 [Roofline: An Insightful Visual Performance Model for Multicore Architectures](https://doi.org/10.1145/1498765.1498785)，Communications of the ACM 52(4), 2009, 65–76。
