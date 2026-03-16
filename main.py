import matplotlib.pyplot as plt
import os

from PID_Controller import PIDController
from Oven_Simulator import OvenSimulator

def run_exp():
    #Config
    dt = 0.1
    total_time = 300
    steps = int(total_time / dt)
    setpoint = 100.0
    
    #Components
    PID = PIDController(Kp = 5.0, Ki = 0.08, Kd = 0.2, dt=dt, out_min = 0, out_max = 100)
    oven = OvenSimulator(dt=dt, alpha = 0.5, beta = 0.02, t_ambient = 20)
    
    data = {
        "time": [],
        "temp": [],
        "power": [],
        "setpoint": [setpoint] * steps
    }
    
    print(f"Simulation start for {total_time} seconds...")
    
    for i in range(steps):
        t = i * dt
        disturbance = 0
        if t == 2:
            disturbance = -11.0
        if 100 <= t <=169:
            disturbance = -20.0 #another power loss from open the oven
        if 150 <= t <=170:
            disturbance = -15.0 #power loss from open the oven

        current_temp = oven.current_temp
        power = PID.calculate(setpoint,current_temp) #PID decide the temperature
        oven.update(power, disturbance)
        
        data["time"].append(t)
        data["temp"].append(current_temp)
        data["power"].append(power)
        
    plot_results(data)
    
def plot_results(data):
    if not os.path.exists('results'):
        os.makedirs('results')
    
    fig, (ax1, ax2) = plt.subplots(2,1, figsize=(12, 8), sharex=True)
    
    #Temperature graphic
    ax1.plot(data["time"], data["temp"], color='#e74c3c', label='Mesure Temperature (°C)', linewidth=2)
    ax1.axhline(y=100, color='black', linestyle='--', alpha=0.6, label='Setpoint (100°C)')
    ax1.set_ylabel('Degrees Celsius')
    ax1.set_title('PID control Oven temperature with disturbance at t=150secons')
    ax1.legend()
    ax1.grid(True, linestyle=':', alpha=0.6)
    
    #Power graphic
    ax2.fill_between(data["time"], data["power"], color='#3498db', alpha=0.3, label='Power command (%)')
    ax2.plot(data["time"], data["power"], color='#2980b9', linewidth=1.5)
    ax2.set_ylabel('Power (%)')
    ax2.set_xlabel('Time (seconds)')
    ax2.set_ylim(-5, 105)
    ax2.legend()
    ax2.grid(True, linestyle=':', alpha=0.6)
    
    plt.tight_layout()
    plt.savefig('results/simulation_plot.png')
    print("Succes!")
    plt.show()

if __name__ == "__main__":
    run_exp()