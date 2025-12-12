import matplotlib.pyplot as plt
import matplotlib.animation as animation

fig, ax = plt.subplots(figsize=(5,7))
ax.set_xlim(-2, 2)
ax.set_ylim(0, 20)
ax.set_aspect('equal')
ax.axis('off')

red = plt.Circle((0,0), 0.3, color='red')
blue_left = plt.Circle((-0.6,0), 0.2, color='blue')
blue_right = plt.Circle((0.6,0), 0.2, color='blue')

ax.add_patch(red)
ax.add_patch(blue_left)
ax.add_patch(blue_right)

y = 0
energy = 100

def update(frame):
    global y, energy
    if energy <= 0:
        return red, blue_left, blue_right
    y += 0.2
    energy -= 1
    offset = 0.3 * ((-1)**frame)
    red.center = (0, y)
    blue_left.center = (-0.6, y + offset)
    blue_right.center = (0.6, y - offset)
    return red, blue_left, blue_right

ani = animation.FuncAnimation(fig, update, frames=100, interval=200, blit=True)
ani.save("tree_output/creature_root.mp4", writer="ffmpeg")
print("✅ Animation terminée : tree_output/creature_root.mp4")
