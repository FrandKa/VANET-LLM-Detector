import os
import traci
from sumolib import checkBinary

# 确认 SUMO_HOME 环境变量已正确设置
if 'SUMO_HOME' not in os.environ:
    raise EnvironmentError("SUMO_HOME environment variable not set")

# 检查 SUMO 二进制文件路径
sumoBinary = checkBinary('sumo-gui')  # 或 'sumo' 以运行无GUI版本

# 打印 SUMO 二进制文件路径以进行调试
print(f"SUMO binary path: {sumoBinary}")

# 设置SUMO配置文件路径
sumo_config_file = "demo03.sumocfg"

# 创建存储截图的目录
output_dir = "screenshots"
os.makedirs(output_dir, exist_ok=True)

# 启动仿真
sumoCmd = [sumoBinary, "-c", sumo_config_file]
try:
    traci.start(sumoCmd)
    print("SUMO started successfully!")
except traci.exceptions.FatalTraCIError as e:
    print(f"Error starting SUMO: {e}")
    exit()

step = 0
while traci.simulation.getMinExpectedNumber() > 0:
    traci.simulationStep()

    # 捕获当前帧并存储到指定目录
    screenshot_path = os.path.join(output_dir, f"frame_{step}.png")
    try:
        traci.gui.screenshot(traci.gui.DEFAULT_VIEW, screenshot_path)
    except traci.exceptions.TraCIException as e:
        print(f"Error taking screenshot at step {step}: {e}")

    step += 1

traci.close()
