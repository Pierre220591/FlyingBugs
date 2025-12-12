import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

energy = 10.0
cost_per_flap = 0.35
flap_period = 2.0
graph_length = 2.0
lift_per_flap = 0.5 * graph_length
survival_threshold_y = 15.0
fps = 30
dt = 1.0/fps

x0,y=2.0,0.0
alive=True
t=0.0
body_traj=[]; wings_traj=[]; energy_traj=[]

def wing_positions(xc,yc,phi):
    left=[xc+np.cos(phi+np.pi),yc+np.sin(phi+np.pi)]
    right=[xc+np.cos(-phi),yc+np.sin(-phi)]
    return np.array(left),np.array(right)

next_flap=flap_period
while t<60:
    if alive and t>=next_flap:
        if energy>=cost_per_flap:
            energy-=cost_per_flap
            y+=lift_per_flap
            next_flap+=flap_period
        else: alive=False
    if alive and y>=survival_threshold_y: break
    phi=0.