% LIF Neuron Visualization in Octave
clc; clear all; close all;

% Parameters
u_rest = -65;       % Resting potential [mV]
R = 10;             % Membrane resistance [MOhm]
I0 = 1.5;           % Input current [nA]
tau_m = 20;         % Membrane time constant [ms]
u_th = -50;         % Spike threshold [mV]

% Time vector
t = 0:0.1:100  % ms

% Full LIF solution (exponential)
u_exp = u_rest + R*I0*(1 - exp(-t./tau_m));

% Short-time linear approximation: valid for t << tau_m
t_linear = t(t <= 5);  % first 5 ms
u_linear = u_rest + (R*I0/tau_m) .* t_linear;

% Plot
figure;
hold on; grid on;
plot(t, u_exp, 'b', 'LineWidth', 2);
plot(t_linear, u_linear, 'r--', 'LineWidth', 2);
plot([min(t) max(t)], [u_th u_th], 'k--');  % Threshold line

xlabel('Time [ms]');
ylabel('Membrane potential u(t) [mV]');
title('LIF Neuron: Linear vs Exponential Voltage');
legend('Exponential solution','Linear approx (short t)','Threshold');

hold off;

