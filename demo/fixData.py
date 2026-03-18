import pandas as pd
import numpy as np

# 读取 CSV 文件
file_path = 'data.csv'  # 请将此路径替换为你的文件路径
data = pd.read_csv(file_path)  # 尝试使用默认的逗号分隔符

# 去除列名前后的空格
data.columns = data.columns.str.strip()

# 打印所有列名以检查
print("处理后的列名:", data.columns.tolist())

# 初始化一个空的列表来存储处理后的结果
processed_data = []

# 遍历每一行数据
for index, row in data.iterrows():
    # 读取必要的数据
    pseudonym = row['Pseudonym']
    gps_coord_x = row['gps_coord_x']
    gps_coord_y = row['gps_coord_y']
    pos_x = row['pos_x']
    pos_y = row['pos_y']
    pos_confidence_x = row['pos_confidence_x']
    pos_confidence_y = row['pos_confidence_y']
    speed_x = row['speed_x']
    speed_y = row['speed_y']
    speed_confidence_x = row['speed_confidence_x']
    speed_confidence_y = row['speed_confidence_y']
    accel_x = row['accel_x']
    accel_y = row['accel_y']
    accel_confidence_x = row['accel_confidence_x']
    accel_confidence_y = row['accel_confidence_y']
    heading_x = row['heading_x']
    heading_y = row['heading_y']
    heading_confidence_x = row['heading_confidence_x']
    heading_confidence_y = row['heading_confidence_y']
    creation_time = row['creation_time']
    label = row['label']

    # 计算实际速度、加速度和航向
    speed = (speed_x ** 2 + speed_y ** 2) ** 0.5
    # 计算加速度并考虑方向性
    if accel_x == 0 and accel_y == 0:
        accel = 0  # 如果两个分量都是零，加速度为零
    elif (accel_x > 0 and accel_y > 0) or (accel_x < 0 and accel_y < 0):
        accel = (accel_x ** 2 + accel_y ** 2) ** 0.5 * np.sign(accel_x)  # 保持同一方向
    elif (accel_x > 0 and accel_y < 0) or (accel_x < 0 and accel_y > 0):
        print(f"Warning: Inconsistent acceleration direction at index {index}.")
        # 可以选择抛出异常或设置为 NaN 或其他值，这里我们选择 NaN
        accel = np.nan

        # 如果加速度分量都是零，设置加速度为零
    else:
        accel = (accel_x ** 2 + accel_y ** 2) ** 0.5 * np.sign(accel_x)
    heading = (heading_x ** 2 + heading_y ** 2) ** 0.5

    # 将处理后的数据添加到列表中
    processed_data.append({
        'creation_time': creation_time,
        'gps_coord_x': gps_coord_x,
        'gps_coord_y': gps_coord_y,
        'speed': speed,
        'accel_Y': accel_y,
        'label': label,
    })

# 将处理后的数据转换为 DataFrame
processed_df = pd.DataFrame(processed_data)

# 将结果写入新的 CSV 文件
processed_df.to_csv('processed_data1.csv', index=False)

print("数据处理完成，结果已保存到 processed_data1.csv")
# 108850
#
