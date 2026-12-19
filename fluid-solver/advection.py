import numpy as np 
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter 


"""
Diffusion makes a blob of water spread out. 
Advection makes a blob get carried along the flow, i.e. upstream to downstream
"""

# Initialise the grid
# L = metres, box length
# N = array points
N, L = 120, 1.0

# dx = box length / number of points = physical width of a single grid cell
dx = L / N

xs = np.linspace(0, L, N)
X, Y = np.meshgrid(xs,xs)
cx = cy = L/2 
omega = 2.0      # rotation speed

# The swirl, velocity field
# This part explains why the blob circles, because the velocity field we built points in circles
u = -omega * (Y - cy) # x-velocity
v = omega * (X - cx)  # y-velocity
speed_max = np.abs(np.hypot(u, v)).max()

# at every point we set a velocity so the whole box spin around its centre
# like a merry-go-round

# Courant-Friedrichs-Lewy condition : a stability rule that sets how big a time step you can take 
# for a given grid spacing, and wave flow speed
# A clock relative to the simulation, completely separate from real-world clock time
# i.e. fluid must not cross more than one cell per tick
# Per tick, the fluid cannot flow further than one grid cell's width

dt = 0.5 * dx / speed_max 
CFL = dt * speed_max / dx

#The thing being carried : a dye blod, off centre
dye = np.exp(-(((X-0.5)**2 + (Y-0.75)**2) / 0.01))
# exp(-distance)^2 is the standard way to make a soft blob
#because no hard edge to cause numerical trouble

def advect(dye):
    ddx = np.where(u > 0,
                   (dye - np.roll(dye, 1, axis=1)), #flow from left -> use left neighbour
                   (np.roll(dye, -1, axis=1) - dye)) #flow from right -> use right neighbour
    ddy = np.where(v > 0,
                   (dye - np.roll(dye, 1, axis=0)),
                   (np.roll(dye, -1, axis=0) - dye))
    return dye - dt * (u * ddx / dx + v * ddy / dx )

frames = []
for s in range(1200):
    dye = advect(dye)
    if s % 12 == 0 :
        frames.append(dye.copy())

fig, ax = plt.subplots(figsize=(5,5))
im = ax.imshow(frames[0], cmap='magma', origin='lower', vmin=0, vmax=1)
ax.set_title("Advection: a blob carried by a swirl"); ax.axis('off')


def update(i): im.set_data(frames[i]); return [im]
anim = FuncAnimation(fig, update, frames=len(frames), interval=50, blit=True)
anim.save('advection.gif', writer=PillowWriter(fps=20))

#Speed_max is the fastest flow anywhere in the box (m/s)
#dt = timestep
#CFL ratio = how much of a cell does fluid crosses per tick (has to be lesser than 1)
#blob peak start = brightest point; blob end = faded to 0.49 as it travelled.
# This fade is called numerical smearing
print(f"speed_max={speed_max:.2f}, dt={dt:.5f}, CFL ratio={dt*speed_max/dx:.2f} (<1 = stable)")
print(f"blob peak start=1.00, end={frames[-1].max():.2f}  (drop = numerical smearing)")
