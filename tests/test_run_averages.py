# tests/test_run_averages.py
import numpy as np
from pathlib import Path

from sagittal_average import run_averages  # __init__.py 里已经导出了


def test_run_averages_averages_over_rows(tmp_path):
    # 1. 创建输入数据：20x20，只有最后一行是 1
    data_input = np.zeros((20, 20), dtype=int)
    data_input[-1, :] = 1

    # 2. 把它保存到一个临时目录里的 csv 文件（不会影响仓库）
    input_path = tmp_path / "brain_sample.csv"
    output_path = tmp_path / "brain_average.csv"
    np.savetxt(input_path, data_input, fmt="%d", delimiter=",")

    # 3. 构造期望值：长度为 20，一路 0，最后一个是 1
    expected = np.zeros(20)
    expected[-1] = 1

    # 4. 调用我们要测试的函数
    run_averages(file_input=str(input_path), file_output=str(output_path))

    # 5. 读回结果
    result = np.loadtxt(output_path, delimiter=",")

    # 6. 比较结果是否和期望一致
    np.testing.assert_array_equal(result, expected)
