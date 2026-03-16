# Oven PID Control Simulator

A Python simulator of a thermal process controlled by a discrete-time PID algorithm. The simulator models the thermal dynamics of an oven and allows users to experiment with different PID parameters to see how they affect the system's response.

Features:
- Simulates the thermal behavior of an oven with a given setpoint temperature.
- Implements a discrete-time PID control algorithm to adjust the oven's heating power.
- Provides a simple interface for users to input PID parameters and observe the system's response over time.
- Visualizes the temperature response of the oven using matplotlib.

Usage:
 1. Install the required libraries:
        pip install matplotlib
 2. Run the simulator:
        `python oven_pid_simulator.py`
 3. Input the desired PID parameters (Kp, Ki, Kd) and the setpoint temperature.
 4. Observe the temperature response of the oven over time and adjust the PID parameters as needed to achieve the desired performance.

 The simulator allows users to experiment with different scenarios(like the ones in the code) to see how the system responds to disturbances and changes in setpoint temperature. PID controls the example oven's temperature and makes them reach the setpoint temperature after a disturbance.

 Author: Dumitru Gabriel Justin