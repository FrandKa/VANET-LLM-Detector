import pandas as pd
import numpy as np

# 读取 CSV 文件
file_path = 'processed_data4.csv'  # 请将此路径替换为你的文件路径
data = pd.read_csv(file_path)  # 尝试使用默认的逗号分隔符
sensor1 = pd.read_csv('sensor1.csv', header=None)
# print(sensor1.iloc[0][0])

# 打印所有列名以检查
print("原始列名:", data.columns.tolist())

# 去除列名前后的空格
data.columns = data.columns.str.strip()

# 再次打印列名以确认更改
print("处理后的列名:", data.columns.tolist())

# 初始化一个空的列表来存储结果
result_data = []

# 当前行索引
current_index = 0
# ,InVehicle_Longitudinal_Speed,GPS_Speed,InVehicle_Longitudinal_Accel
# 遍历数据的每一行
print(len(sensor1))
print(len(data))
while current_index < len(data):
    # 生成一个 0-5 的随机数
    random_number = np.random.randint(0, 6)


    if random_number == 0:
        # 如果是 0，生成一个 5-9 的随机数 jump
        jump = np.random.randint(5, 10)

        # 获取当前行的 pos_x 和 pos_y 数据
        speed = data.iloc[current_index]['InVehicle_Longitudinal_Speed']
        sensor1.iloc[current_index, 0] = '1.000000000000000000e+00'

        # 将当前行添加到结果列表
        result_data.append(data.iloc[current_index])  # 添加当前行到列表
        current_index += 1

        # 跳过 jump 行
        for i in range(jump):
            # 更新当前行的 label 为 "ConstPos"
            if current_index == len(data):
                break
            data.at[current_index, 'InVehicle_Longitudinal_Speed'] = speed
            sensor1.iloc[current_index, 0] = '1.000000000000000000e+00'

            # 将当前行添加到结果列表
            result_data.append(data.iloc[current_index])  # 添加当前行到列表
            current_index += 1


    else:
        # 如果是 1-5，进入下一行
        sensor1.iloc[current_index, 0] = '0.000000000000000000e+00'
        result_data.append(data.iloc[current_index])  # 添加当前行到列表
        current_index += 1

# 将结果列表转换为 DataFrame，并写入新的 CSV 文件
result_df = pd.DataFrame(result_data)
result_df.to_csv('data_const_speed.csv', index=False)
sensor1.to_csv('sensor1.csv', index=False)

print("数据处理完成，结果已保存到 data_const_speed.csv")
