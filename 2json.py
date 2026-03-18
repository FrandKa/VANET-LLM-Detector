import os
import shutil
import json

folder_path = "/home/instantf2md/F2MD/f2md-results/IRTSystemXScenario-ITSG5/MDBsms_V1_2024-11-6_9:9:46"
old_ext = ".bsm"
new_ext = ".json"

# 获取目录下所有文件
for filename in os.listdir(folder_path):
    # 判断文件是否是 .bsm 后缀
    if filename.endswith(old_ext):
        old_path = os.path.join(folder_path, filename)
        
        # 读取 .bsm 文件内容
        try:
            with open(old_path, 'r') as bsm_file:
                # 假设 .bsm 文件内容为可转换为 JSON 的格式
                content = bsm_file.read()
                
                # 这里需要根据实际情况处理内容，假设直接转换为字典
                # 例如，如果内容是以某种格式存储的，可以使用适当的解析方法
                data = {
                    "content": content  # 示例，具体处理根据实际情况调整
                }
                
                # 生成新的 JSON 文件名
                new_filename = filename.replace(old_ext, new_ext)
                new_path = os.path.join(folder_path, new_filename)
                
                # 写入 JSON 文件
                with open(new_path, 'w') as json_file:
                    json.dump(data, json_file, indent=4)
                
                print(f"生成 JSON 文件: {new_path}")

            # 删除原始的 .bsm 文件
            os.remove(old_path)
            print(f"已删除文件: {old_path}")

        except Exception as e:
            print(f"处理文件 {old_path} 时出错: {e}")
