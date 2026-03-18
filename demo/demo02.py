import pandas as pd

# 读取CSV文件
sensor1 = pd.read_csv('sensor1.csv')

# 修改特定单元格
current_index = 0  # 替换为你想要修改的行索引
sensor1.iloc[current_index, 0] = '1.000000000000000000e+00'

# 如果需要修改第二个元素（下一行），可以这样做
sensor1.iloc[current_index + 1, 0] = '1.000000000000000000e+00'

# 将修改后的DataFrame写回CSV文件
sensor1.to_csv('sensor1.csv', index=False)
