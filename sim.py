# a simulation project to help me learn transformations
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon
from matplotlib.animation import FuncAnimation

dt = 0.01 # time interval of .01
v = 5.0 # velocity
r = 4.5 # turn radius
# center of triangle is 4.5, 4.5

triangle_world = np.array([
    [4.0, 4.0],
    [5.0, 4.0],
    [4.5, 5.0],
])
# columns are x,y rows are different points of the triangle
x = 0.0 # global position
y = 0.0
theta = 0.0

# this coordinate system is relative to the y-axis to closer resemble NED
vx = v * np.sin(theta) # 0 
vy = v * np.cos(theta) # 5

xs = [x]
ys = [y] 
thetas = [theta]

# straight line
ticks_cp1 = int(round(4.5 / (v * dt))) # amount of ticks it takes to reach checkpoint 1
for _ in range(ticks_cp1):
    x += vx * dt
    y += vy * dt
    xs.append(x)
    ys.append(y)
    thetas.append(theta)

# half circle
turn_time = np.pi * r / v                # time it should take to do the half circle
ticks_cp2 = int(round(turn_time / dt)) # ticks it should take to do the half circle

for _ in range(ticks_cp2):
    dx = 4.5 - x # x-axis distance from the body to the center
    dy = 4.5 - y # y-axis same thing
    dist = np.hypot(dx, dy) # the euclidian distance between the body and the center
    ux = dx / dist
    uy = dy / dist     # unit vector toward center 

    a = v**2 / r # centripetal acceleration = v^2/r    
    ax = a * ux # apply acceleration to the unit vectors
    ay = a * uy

    vx += ax * dt # update velocity 
    vy += ay * dt

    x += vx * dt # update positions
    y += vy * dt
    theta = np.arctan2(vx, vy) # angle formed by the tangent to the half circle (at that instant)  and the y axis.

    xs.append(x)
    ys.append(y)
    thetas.append(theta)

xs = np.array(xs)
ys = np.array(ys)
thetas = np.array(thetas)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

# FIXED VIEW GRAPH
ax1.plot(xs, ys, 'o', markersize=2, color="green")
tri_patch = Polygon(triangle_world, closed=True, color="red")
ax1.add_patch(tri_patch)
ax1.set_aspect('equal')
ax1.autoscale()
ax1.grid(True)
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_title("Fixed View")

# GLOBAL TO BODY GRAPH
def to_body_frame(triangle_world, x, y, theta):
    c = np.cos(theta)
    s = np.sin(theta)
    mult_mat = np.array([[c, s],
                       [-s, c]])
    shifted = triangle_world - np.array([x, y]) # translate
    return shifted @ mult_mat.T # rotate

def update(frame):
    tri_patch.set_xy(triangle_frames[frame])
    return tri_patch,

triangle_frames = [to_body_frame(triangle_world, xs[i], ys[i], thetas[i]) for i in range(len(xs))]
tri_patch = Polygon(triangle_frames[0], closed=True, color="red")
ax2.add_patch(tri_patch)
ax2.set_aspect('equal')
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_title("Object's POV")
ax2.set_xlim(-6,6)
ax2.set_ylim(-6,6)
ax2.grid(True)
ani = FuncAnimation(fig, update, frames=len(xs), interval=30, blit=False)
plt.show()