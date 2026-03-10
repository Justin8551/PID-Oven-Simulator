import random

class OvenSimulator:
    def __init__(self, dt, alpha, beta, t_ambient):
        self.dt = dt
        self.alpha = alpha
        self.beta = beta
        self.t_ambient = t_ambient
        
        self.current_temp = t_ambient #The oven starts with the room's temperature
    
    def update(self, power_input, disturbance=0):
        
        heat_loss = self.beta * (self.current_temp - self.t_ambient)
        
        dT_dt = self.alpha * power_input - heat_loss + disturbance #Temperature variation
        
        self.current_temp = self.current_temp + dT_dt * self.dt #vartiation * time
        
        senzor_noise = random.uniform(-0.1, 0.1) #senzor imperfection
        
        return self.current_temp + senzor_noise