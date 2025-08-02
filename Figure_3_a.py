import matplotlib.pyplot as plt
import numpy as np

v = 1.5

fig, ax = plt.subplots(figsize=(8, 6))

V_vals = np.linspace(0, v, 300)
for V in V_vals:
    vr_min = v - V
    vr_max = v + V
    ax.plot([V, V], [vr_min, vr_max], color='skyblue', alpha=0.3)

vr_vals = np.linspace(0, v, 300)
for vr in vr_vals:
    V_min = v - vr
    V_max = v + vr
    ax.plot([V_min, V_max], [vr, vr], color='orange', alpha=0.3)

V_bound = np.linspace(0, v, 300)
vr_lower = v - V_bound
vr_upper = v + V_bound
ax.plot(V_bound, vr_lower, 'b--', label=r'$v_r = v - V$')
ax.plot(V_bound, vr_upper, 'r--', label=r'$v_r = v + V$')

ax.set_xticks([v])
ax.set_yticks([v])
ax.set_xticklabels([r'$v$'], fontsize=14)
ax.set_yticklabels([r'$v$'], fontsize=14)

ax.set_xlabel(r'$V$', fontsize=16)
ax.set_ylabel(r'$v_r$', fontsize=16)
ax.set_title(r'Change of Order of Integration in the $(V, v_r)$ Plane', fontsize=16)
ax.legend(fontsize=12)
ax.grid(True)

ax.set_xlim(0, 2.5 * v)
ax.set_ylim(0, 2.5 * v)

plt.tight_layout()
plt.show()
