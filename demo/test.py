import math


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

    distance = R * c  # 计算距离
    return distance


# 输入坐标
lat1, lon1 = 48.714663, 2.182266
lat2, lon2 = 48.714606, 2.18259

# 计算距离
distance = haversine(lat1, lon1, lat2, lon2)
print(f"两点之间的距离为: {distance * 1000:.10f} 米")
