import os
import traci
import sumolib

# 创建存储截图的目录
output_dir = "screenshots"
os.makedirs(output_dir, exist_ok=True)

# 启动仿真
sumoCmd = ["sumo-gui", "-c", "demo03.sumocfg"]
traci.start(sumoCmd)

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
