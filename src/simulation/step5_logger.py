import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random, csv, datetime

MAX_REDS = 4
MAX_BLUES = 6

class Creature:
    def __init__(self, cid, x, reds, blues_per_red, logger):
        self.cid = cid
        self.x = x
        self.base_y = 0.0
        self.reds = reds
        self.blues_per_red = blues_per_red
        self.current_index = len(blues_per_red)-1  # rouge courant = dernier
        self.energy = 10.0
        self.alive = True
        self.next_flap = 2.0
        self.flap_period = 2.0
        self.red_traj = []
        self.blue_traj = []
        self.links_traj = []
        self.energy_traj = []
        self.logger = logger

    def total_blues(self):
        return sum(self.blues_per_red)

    def length(self):
        return self.reds + self.total_blues()

    def lift_per_flap(self):
        return 0.5 * self.length()

    def cost_per_flap(self):
        blues = self.total_blues()
        if blues % 2 == 0:
            return 0.3 + 0.2*self.reds - 0.1*blues
        else:
            return 0.3 + 0.2*self.reds - 0.1*(blues-1)

    def mutate(self, t):
        cur_b = self.blues_per_red[self.current_index]
        if cur_b >= MAX_BLUES:
            if self.reds < MAX_REDS:
                self.reds += 1
                self.blues_per_red.append(0)
                self.current_index = self.reds-1
                self.logger.log(t, self.cid, "mutation_forced_red", self.energy, self.reds, self.total_blues())
            else:
                self.logger.log(t, self.cid, "mutation_blocked", self.energy, self.reds, self.total_blues())
            return
        if random.random() < 0.5:
            self.blues_per_red[self.current_index] += 1
            self.logger.log(t, self.cid, "mutation_left_blue", self.energy, self.reds, self.total_blues())
        else:
            if self.reds < MAX_REDS:
                self.reds += 1
                self.blues_per_red.append(0)
                self.current_index = self.reds-1
                self.logger.log(t, self.cid, "mutation_right_red", self.energy, self.reds, self.total_blues())
            else:
                self.blues_per_red[self.current_index] += 1
                self.logger.log(t, self.cid, "mutation_left_blue_fallback", self.energy, self.reds, self.total_blues())

    def step(self, t, dt):
        if self.alive and t >= self.next_flap:
            cost = self.cost_per_flap()
            if self.energy >= cost:
                self.energy -= cost
                self.base_y += self.lift_per_flap()
                self.next_flap += self.flap_period
                self.logger.log(t, self.cid, "flap_success", self.energy, self.reds, self.total_blues(), cost, self.lift_per_flap())
            else:
                self.alive = False
                self.logger.log(t, self.cid, "flap_failed_energy", self.energy, self.reds, self.total_blues())
        if self.alive and self.base_y >= 15.0:
            self.base_y = 0.0
            self.energy += 10.0
            self.logger.log(t, self.cid, "reached_height_teleport", self.energy, self.reds, self.total_blues())
            self.mutate(t)
            self.next_flap = t + self.flap_period
        if not self.alive and self.base_y > 0:
            self.base_y -= 0.05
            if self.base_y < 0:
                self.base_y = 0
                self.logger.log(t, self.cid, "landed", self.energy, self.reds, self.total_blues())
        self.record_frame(t)

    def record_frame(self, t):
        reds = []
        blues = []
        links = []
        phi = 0.6*np.sin(2*np.pi*(t/self.flap_period)) if self.alive else 0
        wing_radius = 0.5
        for i in range(self.reds):
            ry = self.base_y + i*1.0
            rx = self.x
            reds.append([rx, ry])
            for j in range(self.blues_per_red[i]):
                side = -1 if (j % 2 == 0) else +1
                bx = rx + side*wing_radius*np.cos(phi)
                by = ry + wing_radius*np.sin(phi)
                blues.append([bx, by])
                links.append(([rx, bx],[ry, by]))
            if i>0:
                prev_ry = self.base_y+(i-1)*1.0
                links.append(([rx, rx],[prev_ry, ry]))
        self.red_traj.append(reds)
        self.blue_traj.append(blues)
        self.links_traj.append(links)
        self.energy_traj.append(self.energy)

class Logger:
    def __init__(self, filename):
        self.file=open(filename,"w",newline="")
        self.writer=csv.writer(self.file)
        self.writer.writerow(["time","creature","event","energy","reds","blues","flap_cost","lift"])
    def log(self,t,cid,event,energy,reds,blues,flap_cost="",lift=""):
        self.writer.writerow([f"{t:.2f}",cid,event,f"{energy:.2f}",reds,blues,flap_cost,lift])
    def close(self):
        self.file.close()

ts=datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
logger=Logger(f"simulation_log_{ts}.csv")

root = Creature("C0", 2.0, 1, [2], logger)

def random_creature(cid, x):
    reds = random.randint(1,3)
    blues_per_red = []
    for i in range(reds):
        blues_per_red.append(random.randint(0,MAX_BLUES))
    return Creature(cid, x, reds, blues_per_red, logger)

creatures = [
    root,
    random_creature("C1", 6.0),
    random_creature("C2", 10.0),
    random_creature("C3", 14.0),
    random_creature("C4", 18.0)
]

fps=30; dt=1.0/fps; t=0.0
while t<60:
    all_done=True
    for c in creatures:
        c.step(t,dt)
        if c.alive: all_done=False
    if all_done: break
    t+=dt

logger.close()

fig,ax=plt.subplots()
ax.set_xlim(0,20); ax.set_ylim(0,20)
red_dots=[ax.scatter([],[],c="red",s=80) for _ in creatures]
blue_dots=[ax.scatter([],[],c="blue",s=60) for _ in creatures]
lines=[[ax.plot([],[],c="gray")[0] for _ in range(20)] for _ in creatures]

energy_texts=[ax.text(0.05,0.95-0.05*i,"",transform=ax.transAxes,fontsize=9,color="black",va="top") for i in range(len(creatures))]
chrono_text=ax.text(0.95,0.95,"",transform=ax.transAxes,fontsize=10,color="blue",va="top",ha="right")

def update(i):
    artists=[]
    for idx,c in enumerate(creatures):
        if i < len(c.red_traj):
            red_points=np.array(c.red_traj[i]); 
            if red_points.size==0: red_points=np.empty((0,2))
            red_dots[idx].set_offsets(red_points)
            blue_points=np.array(c.blue_traj[i]); 
            if blue_points.size==0: blue_points=np.empty((0,2))
            blue_dots[idx].set_offsets(blue_points)
            for j,(xline,yline) in enumerate(c.links_traj[i]):
                if j<len(lines[idx]): lines[idx][j].set_data(xline,yline)
            energy_texts[idx].set_text(f"{c.cid} E={c.energy_traj[i]:.2f}")
        artists+=[red_dots[idx],blue_dots[idx]]+lines[idx]+[energy_texts[idx]]
    chrono_text.set_text(f"Time: {i/fps:.1f}s")
    artists.append(chrono_text)
    return artists

frames = max(len(c.red_traj) for c in creatures)

ani = animation.FuncAnimation(fig, update, frames=frames, interval=100, blit=True)
ani.save("tree_output/simulation_logger.mp4", writer="ffmpeg")
print("✅ Simulation terminée : tree_output/simulation_logger.mp4")
