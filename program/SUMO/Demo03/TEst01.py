import traci

sumoCmd = ["sumo-gui", "-c", "demo03.sumocfg"]
try:
    traci.start(sumoCmd)
    print("SUMO started successfully!")
except traci.exceptions.FatalTraCIError as e:
    print(f"Error starting SUMO: {e}")
    exit()

# 测试一步仿真
try:
    traci.simulationStep()
    print("Simulation step successful!")
except traci.exceptions.TraCIException as e:
    print(f"Error during simulation step: {e}")

traci.close()
