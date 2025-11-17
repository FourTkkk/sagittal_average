import numpy as np
from sagittal_brain import run_averages
import sys

# 创建一个简单的测试输入
# 这是一个 3x4 的矩阵，代表 3 个矢状/水平面（行），4 个冠状面（列）
input_data = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
])

# 保存测试输入
np.savetxt('test_input.csv', input_data, fmt='%d', delimiter=',')

# 运行函数
run_averages('test_input.csv', 'test_output.csv')

# 读取结果
result = np.loadtxt('test_output.csv', delimiter=',')

# 期望的结果：应该是每个矢状/水平面（行）的平均值
# 即按 axis=1 计算平均，结果应该是 [2.5, 6.5, 10.5]
expected = np.array([2.5, 6.5, 10.5])

print("Input data:")
print(input_data)
print("\nExpected (sagittal/horizontal averages - axis=1):")
print(expected)
print("Shape:", expected.shape)
print("\nActual result:")
print(result)
print("Shape:", result.shape)

# 检查结果 - 需要考虑形状可能不同
if result.shape == expected.shape and np.allclose(result, expected):
    print("\n✓ Test PASSED: Sagittal averages are correct!")
    sys.exit(0)
else:
    print("\n✗ Test FAILED: The averages are not computed correctly!")
    print("\nWhat we got (coronal averages - axis=0):", result)
    print("What we expected (sagittal averages - axis=1):", expected)
    print("\nThe bug: code is averaging across axis=0 (columns) instead of axis=1 (rows)")
    sys.exit(1)
