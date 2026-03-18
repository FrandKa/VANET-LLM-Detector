import pandas as pd
import math


# 定义 Haversine 函数
def haversine(lat1, lon1, lat2, lon2):
    R = 6371.0  # 地球半径，单位为公里

    # 将角度转换为弧度
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)

    # 计算差值
    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad

    # Haversine公式
    a = math.sin(dlat / 2) ** 2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2) ** 2
    c = 2 * math.asin(math.sqrt(a))

    distance = R * c  # 计算距离，单位为公里
    return distance * 1000  # 转换为米


# 读取 processed_data2.csv 文件
file_path = 'processed_data2.csv'  # 请将此路径替换为你的文件路径
data = pd.read_csv(file_path)

# 去除列名前后的空格
data.columns = data.columns.str.strip()

# 初始化一个列表来存储处理后的数据
processed_data = []

# 遍历每一行数据，从第二行开始（索引从1）
for index in range(1, len(data)):
    current_row = data.iloc[index]
    previous_row = data.iloc[index - 1]

    # 获取当前和前一行的 GPS 坐标和时间戳
    gps_coord_x_current = current_row['gps_coord_x']
    gps_coord_y_current = current_row['gps_coord_y']
    gps_coord_x_previous = previous_row['gps_coord_x']
    gps_coord_y_previous = previous_row['gps_coord_y']

    creation_time_current = current_row['creation_time']
    creation_time_previous = previous_row['creation_time']
    label = current_row['label']

    # 计算距离（米）
    distance_meters = haversine(gps_coord_y_previous, gps_coord_x_previous,
                                gps_coord_y_current, gps_coord_x_current)

    # 计算时间间隔（秒）
    time_diff_seconds = creation_time_current - creation_time_previous

    # 计算 GPS_speed（米/秒）
    if time_diff_seconds > 0:
        gps_speed = distance_meters / time_diff_seconds
    else:
        gps_speed = 0  # 如果时间间隔为零，则速度为零

    # 获取当前行的 speed 和 accel_Y
    speed = current_row['speed']
    accel_y = current_row['accel_Y']

    # 将处理后的数据添加到列表中
    processed_data.append({
        'InVehicle_Longitudinal_Speed': speed,
        'GPS_Speed': gps_speed,
        'InVehicle_Longitudinal_Accel': accel_y,
        'label': label,
    })

# 将处理后的数据转换为 DataFrame
processed_df = pd.DataFrame(processed_data)

# 将结果写入新的 CSV 文件
processed_df.to_csv('processed_data5.csv', index=True)

print("数据处理完成，结果已保存到 processed_data5.csv")
