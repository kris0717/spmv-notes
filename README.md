# HPCG 的 SpMV 实验记录

本项目只测双精度矩阵向量乘法 y = Ax。问题是，三维网格产生的稀疏矩阵，每一行只有几个到几十个非零元，把循环改成向量指令究竟有没有用？

- [代码、测试与运行入口](https://github.com/kris0717/hpcg/tree/master/spmv)
- [上游参考实现](https://github.com/hpcg-benchmark/hpcg/blob/114602d458d1034faa52b71e4c15aba9b3a17698/src/ComputeSPMV_ref.cpp)
- [输入与出处](sources.md)
- [实验记录](log.md)

独立完成的小组项目。这里保留技术决策及实验记录，个人学号和带学号的提交件仅用于课程平台。
