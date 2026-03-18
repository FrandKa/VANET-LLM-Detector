import os
import shutil

folder_path = "D:\\Paper\\data\\30%\\MDBsms_5_13\\"
old_ext = ".bsm"
new_ext = ".json"

# 获取目录下所有文件
for filename in os.listdir(folder_path):

    # 判断文件是否是.old_ext后缀，如果是则更改后缀名
    if filename.endswith(old_ext):
        new_filename = filename.replace(old_ext, new_ext)
        # 构建旧路径和新路径
        old_path = os.path.join(folder_path, filename)
        new_path = os.path.join(folder_path, new_filename)
        # 执行更改后缀名的操作
        shutil.move(old_path, new_path)

