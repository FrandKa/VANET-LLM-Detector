import os
import pandas as pd
import json

# 设置json所在的文件夹路径和输出csv文件的路径
json_folder_path = "D:/Paper/time_series_data_2023_7_10/MDBsms"
output_csv_path = "D:/Paper/time_series_data_2023_7_10/MDBsms/data.csv"


# 将所有json数据读取并合并到一个DataFrame中
all_data = pd.DataFrame()
for filename in os.listdir(json_folder_path):
    if filename.endswith('.json'):
        filepath = os.path.join(json_folder_path, filename)
        with open(filepath, 'r') as f:
            data = json.loads(f.read())

        df = pd.json_normalize(data)

        bsm = data['BsmPrint']['BSMs'][0]

        pseudonym = bsm['Pseudonym']
        df['Pseudonym'] = pseudonym

        real_id = bsm['RealId']
        df['RealId'] = real_id

        creation_time = bsm['CreationTime']
        df['creation_time'] = creation_time

        arrival_time = bsm['ArrivalTime']
        df['arrival_time'] = arrival_time

        gps_coord_x = bsm['GpsCoord'][0]
        df['gps_coord_x'] = gps_coord_x

        gps_coord_y = bsm['GpsCoord'][1]
        df['gps_coord_y'] = gps_coord_y

        gps_coord_z = bsm['GpsCoord'][2]
        df['gps_coord_z'] = gps_coord_z

        pos_x = bsm['Pos'][0]
        df['pos_x'] = pos_x

        pos_y = bsm['Pos'][1]
        df['pos_y'] = pos_y

        pos_z = bsm['Pos'][2]
        df['pos_z'] = pos_z

        pos_confidence_x = bsm['PosConfidence'][0]
        df['pos_confidence_x'] = pos_confidence_x

        pos_confidence_y = bsm['PosConfidence'][1]
        df['pos_confidence_y'] = pos_confidence_y

        pos_confidence_z = bsm['PosConfidence'][2]
        df['pos_confidence_z'] = pos_confidence_z

        speed_x = bsm['Speed'][0]
        df['speed_x'] = speed_x

        speed_y = bsm['Speed'][1]
        df['speed_y'] = speed_y

        speed_z = bsm['Speed'][2]
        df['speed_z'] = speed_z

        speed_confidence_x = bsm['SpeedConfidence'][0]
        df['speed_confidence_x'] = speed_confidence_x

        speed_confidence_y = bsm['SpeedConfidence'][1]
        df['speed_confidence_y'] = speed_confidence_y

        speed_confidence_z = bsm['SpeedConfidence'][2]
        df['speed_confidence_z'] = speed_confidence_z

        accel_x = bsm['Accel'][0]
        df['accel_x'] = accel_x

        accel_y = bsm['Accel'][1]
        df['accel_y'] = accel_y

        accel_z = bsm['Accel'][2]
        df['accel_z'] = accel_z

        accel_confidence_x = bsm['AccelConfidence'][0]
        df['accel_confidence_x'] = accel_confidence_x

        accel_confidence_y = bsm['AccelConfidence'][1]
        df['accel_confidence_y'] = accel_confidence_y

        accel_confidence_z = bsm['AccelConfidence'][2]
        df['accel_confidence_z'] = accel_confidence_z

        heading_x = bsm['Heading'][0]
        df['heading_x'] = heading_x

        heading_y = bsm['Heading'][1]
        df['heading_y'] = heading_y

        heading_z = bsm['Heading'][2]
        df['heading_z'] = heading_z

        heading_confidence_x = bsm['HeadingConfidence'][0]
        df['heading_confidence_x'] = heading_confidence_x

        heading_confidence_y = bsm['HeadingConfidence'][1]
        df['heading_confidence_y'] = heading_confidence_y

        heading_confidence_z = bsm['HeadingConfidence'][2]
        df['heading_confidence_z'] = heading_confidence_z


        del df['BsmPrint.BSMs']
        del df['BsmPrint.BsmCheck.inT']
        del df['BsmPrint.Metadata.mbType']
      # del df['BsmPrint.Metadata.generationTime']
        del df['BsmPrint.Metadata.receiverId']
      # del df['BsmPrint.Metadata.receiverPseudo']
        del df['RealId']
        del df['gps_coord_z']
        del df['pos_z']
        del df['pos_confidence_z']
        del df['speed_z']
        del df['speed_confidence_z']
        del df['accel_z']
        del df['accel_confidence_z']
        del df['heading_z']
        del df['heading_confidence_z']


        # 将BsmPrint.Metadata.attackT移动到到DataFrame的尾部
        attackType = df.pop("BsmPrint.Metadata.attackType")
        df["label"] = attackType

        all_data = pd.concat([all_data, df], ignore_index=True)

# 将合并后的DataFrame写入到csv文件中
all_data.to_csv(output_csv_path, index=False)



