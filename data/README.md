# 读数说明

两个目录各自包含一次完整运行。main 是第一次，repeat 是同一个可执行文件再次启动后的结果。主表固定使用第一次运行。平台和编译参数在各自的 build.json 中，第二次沿用同一份编译记录。

| 文件 | 内容 |
|---|---|
| raw.csv | 5 种矩阵 × 5 档线程 × 4 个内核 × 11 轮，共 1,100 行 |
| calibration.csv | 每档线程测 11 轮连续向量运算及寄存器 FMA，共 55 行 |
| summary.csv | 每组 11 轮取中位数和含端点四分位数，共 100 行 |
| calibration_summary.csv | 两项校准各按线程数取中位数 |

内核由 [996b3c6](https://github.com/kris0717/hpcg/tree/996b3c61a5efddc2862856decf1df2b0c7a85342/spmv) 编译，汇总使用 [99c1d66](https://github.com/kris0717/hpcg/blob/99c1d66df01d178269f36d6895b19858544c4678/spmv/analyze.py)。Windows 11 26300，Intel Core Ultra 9 185H，16 核 22 线程，L3 为 24 MiB，物理内存 32 GiB。未使用显卡。OpenMP 不动态调整线程数，不绑定具体核心。桌面系统没有隔离其他任务。

## 字段与单位

- side 是正方体的边长，points 是内部点的模板大小，varying=1 时对角元为 26+(i mod 13)/16，行号从 0 起。rows 与 nnz 是矩阵阶数与实际非零元数。density_pct 是 100 × nnz / rows²。
- trial 从 1 开始。ms 是一批调用的平均毫秒数，96³ 每批 3 次，32³ 每批 20 次。max_abs 是相对于同矩阵单线程上游参考结果的最大逐元素绝对误差。q1_ms、q3_ms 为第一和第三四分位数。
- csr_ms、plan_ms 分别为本次构造矩阵时单次串行转换与扫描时间。它们在相同输入的记录中重复出现，不能重复相加。plan_bytes 仅算区间描述，不含原 CSR 和容器预留空间。simd_rows、simd_pct 只描述 rows 实现能够跨行计算的部分。
- gflops 计每个非零元一次乘和一次加。speedup 的分子为同一输入 ref 的单线程中位数，same_threads 改为同线程数下的 ref 中位数。setup_ms 为各版本需要额外支付的预处理耗时。breakeven 对同线程 ref 计算，取向上舍入的持平调用次数，若不能回收则为空。
- csr_gbs 和 csr_ai 仅用于普通 CSR 和 gather。按每个值 8 B、列号 4 B、每个行指针 4 B，并假设 x 和 y 各访问一遍，得到 12 × nnz + 20 × rows + 4 B。roof_gflops 取同线程下 Triad 中位数乘以该算术强度和 FMA 中位数的较小值。全部带宽为十进制 GB/s。以上是按有效字节数计算的参考值，未读取内存控制器计数器。

原始矩阵由上游 BSD 3-Clause 代码和本实验确定性筛选代码现场生成，不含外部数据集。data/main 和 data/repeat 中均为本机产生的原始记录或其汇总。

## 额外的批量测试

[reuse.csv](reuse.csv) 是从同一份 HPCG 矩阵开始的总耗时记录，和 main、repeat 两组独立。96³、27 点、16 线程，每个批长预热 1 批并测 7 轮。跨行版本每批重建 CSR 和区间，输入向量不变。停表后才检查结果并释放内存。使用核心仓库 [0924e18](https://github.com/kris0717/hpcg/tree/0924e18/spmv) 和主测相同的编译参数。

在同级目录放置两个仓库，进入核心仓库执行 `python spmv/batches.py ../spmv-notes/data/reuse.csv` 即可重算 [reuse_summary.csv](reuse_summary.csv)。total_ms 是一批的墙钟毫秒数。汇总中的 speedup 为上游与跨行版本的总耗时中位数之比，rows_faster 为同一批长下跨行版更快的轮数。
