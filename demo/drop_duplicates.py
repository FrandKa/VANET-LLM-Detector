import pandas as pd

# 读取 CSV 文件
file_path = 'processed_data1.csv'  # 请将此路径替换为你的文件路径
data = pd.read_csv(file_path)

# 去除列名前后的空格
data.columns = data.columns.str.strip()

# 打印所有列名以检查
print("处理后的列名:", data.columns.tolist())

# 使用 drop_duplicates() 方法去重，保留 creation_time 列不考虑重复
# 指定 subset 参数，排除 creation_time 列
processed_data = data.drop_duplicates(subset=data.columns.difference(['creation_time']), keep='first')

# 将结果写入新的 CSV 文件
processed_data.to_csv('processed_data2.csv', index=False)

print("数据处理完成，结果已保存到 processed_data2.csv")
