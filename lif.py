import numpy as np 
import matplotlib.pyplot as plt
# Most of the variables namings are inspired by the book "Neuronal Dynamics" by Wulfram Gerstner et al.
# ---------------------------------------------------------
# Neuron parameters
tau_m = 20.0  #  Time Constant (ms)
R_m = 10.0    # Membrane resistance (MOhms)
U_th = -50.0  # Threshold voltage (mV)
U_rest = -65.0 # Rest voltage (mV)
tau_ref = 2.0 # Refractory period (ms)
# Simulation parameters
dt = 0.1      # Time step (ms)
T = 200.0     # Total simulation time (ms)
time = np.arange(0, T, dt)
# print(len(time))

# External current
I0 = np.zeros_like(time)

# using a linearly increasing current
I0 = 3.0 * time / T
for i, j in enumerate(I0):
    print(i, j)
    
# Initialize membrane potential and spike times
u_t = np.zeros_like(time)


u_t[0] = U_rest # Start at resting potential
spike_times = []
refractory_countdown = 0


# Simulation loop
for i in range(1, len(time)):
    if refractory_countdown > 0:
        u_t[i] = U_rest # During refractory period, u_t remains at reset
        refractory_countdown -= dt
    else:
        # Update membrane potential using Euler method
        du_t_dt = (-(u_t[i-1] - U_rest) + R_m * I0[i-1]) / tau_m
        u_t[i] = u_t[i-1] + dt * du_t_dt
        
        # Check for spike
        if u_t[i] >= U_th:
            u_t[i] = U_rest # Reset after spike
            spike_times.append(time[i])
            refractory_countdown = tau_ref # Start refractory period

# Plotting results
plt.figure(figsize=(10, 6))
plt.plot(time, u_t, label='Membrane Potential')
for spike_t in spike_times:
    plt.axvline(x=spike_t, color='red', linestyle='--', linewidth=0.8, label='Spike' if spike_t == spike_times[0] else "")
plt.xlabel('Time (ms)')
plt.ylabel('Membrane Potential (mV)')
plt.title('Leaky Integrate-and-Fire Neuron Simulation')
plt.legend()
plt.grid(True)
plt.show()
plt.savefig('lif_neuron_simulation.png')