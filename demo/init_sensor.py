import pandas as pd

# 读取 processed_data2.csv 文件
file_path = 'processed_data4.csv'  # 请将此路径替换为你的文件路径
data = pd.read_csv(file_path)

# 去除列名前后的空格
data.columns = data.columns.str.strip()

# 获取行数
num_rows = len(data)
print(num_rows)

# 创建一个 DataFrame，包含 num_rows 行，每行都是 0.000000000000000000e+00
zero_data = pd.DataFrame({'Value': ['0.000000000000000000e+00'] * num_rows})
print(len(zero_data))

# 将数据写入三个 CSV 文件
zero_data.to_csv('sensor1.csv', index=False, header=False)
zero_data.to_csv('sensor2.csv', index=False, header=False)
zero_data.to_csv('sensor3.csv', index=False, header=False)

print("已成功创建 sensor1.csv, sensor2.csv 和 sensor3.csv，包含", num_rows, "行。")
