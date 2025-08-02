import matplotlib.pyplot as plt
import numpy as np

v = 1.5

fig, ax = plt.subplots(figsize=(8, 6))

V_vals = np.linspace(v, 2.5 * v, 300)
for V in V_vals:
    vr_min = V - v
    vr_max = V + v
    ax.plot([V, V], [vr_min, vr_max], color='skyblue', alpha=0.3)

vr_vals = np.linspace(v, 2.5 * v, 300)
for vr in vr_vals:
    V_min = vr - v
    V_max = vr + v
    ax.plot([V_min, V_max], [vr, vr], color='orange', alpha=0.3)

V_bound = np.linspace(v, 2.5 * v, 300)
vr_lower = V_bound - v
vr_upper = V_bound + v
ax.plot(V_bound, vr_lower, 'b--')
ax.plot(V_bound, vr_upper, 'r--')

ax.set_xticks([v])
ax.set_yticks([v])
ax.set_xticklabels([r'$v$'], fontsize=14)
ax.set_yticklabels([r'$v$'], fontsize=14)

ax.set_xlabel(r'$V$', fontsize=16)
ax.set_ylabel(r'$v_r$', fontsize=16)
ax.set_title(r'Change of Order of Integration in the $(V, v_r)$ Plane', fontsize=16)
ax.legend(fontsize=12)
ax.grid(True)

ax.set_xlim(0, 3 * v)
ax.set_ylim(0, 3.5 * v)

plt.tight_layout()
plt.show()
