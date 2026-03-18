import os
import pandas as pd
import json

# 设置json所在的文件夹路径和输出csv文件的路径
json_folder_path = "./MDBsms"
output_csv_path = "./out/data.csv"
count = 0

# 将所有json数据读取并合并到一个DataFrame中
all_data = pd.DataFrame()
rows = []  # 用于存储所有行的数据

for filename in os.listdir(json_folder_path):
    count += 1
    if count % 1000 == 0:
        print(count)
    if filename.endswith('.json'):
        filepath = os.path.join(json_folder_path, filename)
        with open(filepath, 'r') as f:
            data = json.loads(f.read())
        
        # 解析 "content" 字段中的嵌套 JSON
        content_data = json.loads(data['content'])

        # 处理 BsmPrint 数据
        bsm_print = content_data['BsmPrint']
        bsm_check = content_data['BsmPrint']['BsmCheck']
        metadata = content_data['BsmPrint']['Metadata']

        
        # 获取 BSMs 列表（假设至少有一个 BSM）
        bsm_list = bsm_print['BSMs']
        
        for bsm in bsm_list:
            # 创建一个字典来存储当前 BSM 的数据
            # BsmPrint.Metadata.receiverPseudo	BsmPrint.BsmCheck.rpP	
            # BsmPrint.BsmCheck.rP	BsmPrint.BsmCheck.pP	
            # BsmPrint.BsmCheck.sP	BsmPrint.BsmCheck.pC	
            # BsmPrint.BsmCheck.sC	BsmPrint.BsmCheck.psC	
            # BsmPrint.BsmCheck.psmC	BsmPrint.BsmCheck.phC	BsmPrint.BsmCheck.sA	
            # BsmPrint.BsmCheck.bF	BsmPrint.BsmCheck.kPACS	BsmPrint.BsmCheck.kPCS	
            # BsmPrint.BsmCheck.kPSCP	BsmPrint.BsmCheck.kPSCS	BsmPrint.BsmCheck.kPSCSP	
            # BsmPrint.BsmCheck.kPSCSS	BsmPrint.BsmCheck.kSCC	
            # Pseudonym	creation_time	arrival_time	gps_coord_x	gps_coord_y	pos_x	pos_y	
            # pos_confidence_x	pos_confidence_y	speed_x	speed_y	speed_confidence_x	
            # speed_confidence_y	accel_x	accel_y	accel_confidence_x	accel_confidence_y	
            # heading_x	heading_y	heading_confidence_x	heading_confidence_y	label
            bsm_data = {
                'BsmPrint.Metadata.receiverPseudo': metadata['receiverPseudo'],
                'BsmPrint.BsmCheck.rpP': bsm_check['rpP'],
                'BsmPrint.BsmCheck.rP': bsm_check['rP'],
                'BsmPrint.BsmCheck.pP': bsm_check['pP'],
                'BsmPrint.BsmCheck.sP': bsm_check['sP'],
                'BsmPrint.BsmCheck.pC': bsm_check['pC'],
                'BsmPrint.BsmCheck.sC': bsm_check['sC'],
                'BsmPrint.BsmCheck.psC': bsm_check['psC'],
                'BsmPrint.BsmCheck.psmC': bsm_check['psmC'],
                'BsmPrint.BsmCheck.phC': bsm_check['phC'],
                'BsmPrint.BsmCheck.sA': bsm_check['sA'],
                'BsmPrint.BsmCheck.bF': bsm_check['bF'],
                'BsmPrint.BsmCheck.kPACS': bsm_check['kPACS'],
                'BsmPrint.BsmCheck.kPCS': bsm_check['kPCS'],
                'BsmPrint.BsmCheck.kPSCP': bsm_check['kPSCP'],
                'BsmPrint.BsmCheck.kPSCS': bsm_check['kPSCS'],
                'BsmPrint.BsmCheck.kPSCSP': bsm_check['kPSCSP'],
                'BsmPrint.BsmCheck.kPSCSS': bsm_check['kPSCSS'],
                'BsmPrint.BsmCheck.kSCC': bsm_check['kSCC'],
                'Pseudonym': bsm['Pseudonym'],
                'creation_time': bsm['CreationTime'],
                'arrival_time': bsm['ArrivalTime'],
                'gps_coord_x': bsm['GpsCoord'][0],
                'gps_coord_y': bsm['GpsCoord'][1],
                'pos_x': bsm['Pos'][0],
                'pos_y': bsm['Pos'][1],
                'pos_confidence_x': bsm['PosConfidence'][0],
                'pos_confidence_y': bsm['PosConfidence'][1],
                'speed_x': bsm['Speed'][0],
                'speed_y': bsm['Speed'][1],
                'speed_confidence_x': bsm['SpeedConfidence'][0],
                'speed_confidence_y': bsm['SpeedConfidence'][1],
                'accel_x': bsm['Accel'][0],
                'accel_y': bsm['Accel'][1],
                'accel_confidence_x': bsm['AccelConfidence'][0],
                'accel_confidence_y': bsm['AccelConfidence'][1],
                'heading_x': bsm['Heading'][0],
                'heading_y': bsm['Heading'][1],
                'heading_confidence_x': bsm['HeadingConfidence'][0],
                'heading_confidence_y': bsm['HeadingConfidence'][1],
                'label': bsm_print['Metadata']['attackType']  # 将 attackType 移动到这里
            }
            rows.append(bsm_data)  # 将当前 BSM 的数据添加到列表中

# 将所有行的数据转换为DataFrame并合并
if rows:
    all_data = pd.concat([all_data, pd.DataFrame(rows)], ignore_index=True)

# 将合并后的DataFrame写入到csv文件中
all_data.to_csv(output_csv_path, index=False)