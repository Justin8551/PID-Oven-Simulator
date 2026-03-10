class PIDController:
    def __init__(self, Kp, Ki, Kd, dt, out_min, out_max):
        self.Kp = Kp
        self.Ki = Ki
        self.Kd = Kd
        
        self.dt = dt
        
        self.out_min = out_min
        self.out_max = out_max
        
        self.integral_sum = 0
        self.last_error = 0
    
    def calculate(self, setpoint, measured_value):
        error = setpoint - measured_value 
        
        P = self.Kp * error
        D = self.Kd * (error - self.last_error) / self.dt
        
        potential_I = self.integral_sum + (self.Ki * error * self.dt) #Andi-Windup check
        
        output = P + potential_I + D
        
        if(self.out_min <= output <= self.out_max): #if the 2 condition is valid we change the integral_sum
            self.integral_sum = potential_I
            
        output = max(self.out_min, min(self.out_max,output)) #min -> supperior limitation / max -> inferior limitation
        
        self.last_error = error
        
        return output
        