import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# --- 1. Define Constants for the P-V Calculations ---
R = 287.058  # Gas constant for air (J/kg.K)
gamma = 1.4  # Heat capacity ratio for air
T_H = 600.0  # Hot reservoir temperature (K)
T_C = 300.0  # Cold reservoir temperature (K)

# Define initial volume and expansion ratio
V1 = 0.01  # m^3
V2 = 0.02  # m^3 (Isothermal expansion from V1)

# Calculate remaining volumes using isentropic relations: T * V^(gamma-1) = constant
V3 = V2 * (T_H / T_C)**(1 / (gamma - 1))
V4 = V1 * (T_H / T_C)**(1 / (gamma - 1))

# --- 2. Generate Data Arrays for P-V Curves ---
# Process 1-2: Isothermal Expansion
v12 = np.linspace(V1, V2, 100)
p12 = (R * T_H) / v12

# Process 2-3: Isentropic Expansion
p2 = p12[-1]
v23 = np.linspace(V2, V3, 100)
p23 = p2 * (V2 / v23)**gamma

# Process 3-4: Isothermal Compression
v34 = np.linspace(V3, V4, 100)
p34 = (R * T_C) / v34

# Process 4-1: Isentropic Compression
p4 = p34[-1]
v41 = np.linspace(V4, V1, 100)
p41 = p4 * (V4 / v41)**gamma

# --- 3. Set Up the Figure and Subplots ---
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 5))
fig.suptitle('Data Visualization of a Carnot Cycle', fontsize=16, fontweight='bold')

# --- Subplot 1: Schematic of the Cycle ---
ax1.set_title('Carnot Heat Engine Schematic')
ax1.axis('off')
ax1.set_xlim(0, 10)
ax1.set_ylim(0, 10)

# Hot and Cold Reservoirs
ax1.add_patch(patches.Rectangle((3, 8), 4, 1.5, color='red', alpha=0.6))
ax1.text(5, 8.75, '$T_H$ (Hot Reservoir)', ha='center', va='center', fontsize=12, color='white', fontweight='bold')

ax1.add_patch(patches.Rectangle((3, 0.5), 4, 1.5, color='blue', alpha=0.6))
ax1.text(5, 1.25, '$T_C$ (Cold Reservoir)', ha='center', va='center', fontsize=12, color='white', fontweight='bold')

# Heat Engine
engine = patches.Circle((5, 5), 1.5, edgecolor='black', facecolor='lightgrey', lw=2)
ax1.add_patch(engine)
ax1.text(5, 5, 'Heat\nEngine', ha='center', va='center', fontsize=12, fontweight='bold')

# Arrows
ax1.annotate('', xy=(5, 6.5), xytext=(5, 8), arrowprops=dict(facecolor='red', shrink=0.05, width=3))
ax1.text(5.2, 7.25, '$Q_{in}$', fontsize=12, color='red')

ax1.annotate('', xy=(5, 2), xytext=(5, 3.5), arrowprops=dict(facecolor='blue', shrink=0.05, width=3))
ax1.text(5.2, 2.75, '$Q_{out}$', fontsize=12, color='blue')

ax1.annotate('', xy=(8, 5), xytext=(6.5, 5), arrowprops=dict(facecolor='green', shrink=0.05, width=3))
ax1.text(7.25, 5.3, '$W_{net}$', fontsize=12, color='green')

# --- Subplot 2: T-s Diagram ---
ax2.set_title('T-s Diagram')
ax2.set_xlabel('Entropy ($s$)')
ax2.set_ylabel('Temperature ($T$)')

# Define T and s points for the rectangle
S_A, S_B = 1, 4
s_vals = [S_A, S_B, S_B, S_A, S_A]
t_vals = [T_H, T_H, T_C, T_C, T_H]

ax2.plot(s_vals, t_vals, 'k-', lw=2)
ax2.fill(s_vals, t_vals, color='lightgray', alpha=0.5)

# Labels
ax2.text(S_A, T_H, ' A', va='bottom', ha='right', fontsize=12)
ax2.text(S_B, T_H, ' B', va='bottom', ha='left', fontsize=12)
ax2.text(S_B, T_C, ' C', va='top', ha='left', fontsize=12)
ax2.text(S_A, T_C, ' D', va='top', ha='right', fontsize=12)

ax2.set_xticks([S_A, S_B])
ax2.set_xticklabels(['$S_A$', '$S_B$'])
ax2.set_yticks([T_C, T_H])
ax2.set_yticklabels(['$T_C$', '$T_H$'])
ax2.set_xlim(0, 5)
ax2.set_ylim(0, T_H + 100)

# --- Subplot 3: P-V Diagram ---
ax3.set_title('P-V Diagram')
ax3.set_xlabel('Volume ($V$)')
ax3.set_ylabel('Pressure ($P$)')

# Plot the 4 processes
ax3.plot(v12, p12, 'r-', lw=2, label='1-2 (Isothermal Expansion)')
ax3.plot(v23, p23, 'b-', lw=2, label='2-3 (Isentropic Expansion)')
ax3.plot(v34, p34, 'r--', lw=2, label='3-4 (Isothermal Compression)')
ax3.plot(v41, p41, 'b--', lw=2, label='4-1 (Isentropic Compression)')

# Add state labels
ax3.text(V1, p12[0], ' 1', va='bottom', fontsize=12)
ax3.text(V2, p12[-1], ' 2', va='bottom', fontsize=12)
ax3.text(V3, p23[-1], ' 3', va='top', fontsize=12)
ax3.text(V4, p34[-1], ' 4', va='top', fontsize=12)

ax3.legend()
ax3.grid(True, linestyle=':', alpha=0.7)

# --- Display the complete figure ---
plt.tight_layout()
plt.show()