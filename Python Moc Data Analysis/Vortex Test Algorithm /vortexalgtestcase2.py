
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random
import numpy as np
import mplcursors  # pip install mplcursors

# --- Vortex Map Function ---
def vortex_map(a: int, b: int) -> int:
    digits = [int(d) for d in str(a)]
    distributed = [b * d for d in digits]
    flat = [int(d) for x in distributed for d in str(x)]

    result = []
    carry = 0
    for d in flat:
        val = d + carry
        if val >= 10:
            carry = val // 10
            val %= 10
        else:
            carry = 0
        result.append(val)
    if carry:
        result.append(carry)
    return int(''.join(map(str, result)))

# --- Mock Financial Dataset ---
random.seed(42)
num_stocks = 500
stock_prices = [random.randint(10, 10000) for _ in range(num_stocks)]
b = 9

# --- Compute vortex mapped digits ---
simplified_layers = [[int(d) for d in str(vortex_map(price, b))] for price in stock_prices]
max_len = max(len(l) for l in simplified_layers)
padded_layers = [l + [0]*(max_len - len(l)) for l in simplified_layers]
padded_layers = np.array(padded_layers)

# --- Sample for readability ---
sample_rate = 5
padded_layers = padded_layers[::sample_rate]
num_stocks_sampled = padded_layers.shape[0]

x_positions = np.tile(np.arange(max_len), num_stocks_sampled)
y_positions_base = np.repeat(np.arange(num_stocks_sampled), max_len) * 2  # spread rows
vortex_values = padded_layers.flatten()

# --- Animation Setup ---
fig, ax = plt.subplots(figsize=(14, 8))
ax.set_xlim(-2, max_len + 2)
ax.set_ylim(-2, y_positions_base.max() + 2)
ax.set_xlabel("Digit Index", fontsize=12)
ax.set_ylabel("Stock ID (sampled)", fontsize=12)
ax.set_title("Interactive Spinning Vortex Map", fontsize=16)
ax.grid(True, alpha=0.2)

# Discrete colormap for digits 0–9
cmap = plt.get_cmap('tab10', 10)
scatter = ax.scatter(x_positions, y_positions_base, s=20, c=vortex_values, cmap=cmap, alpha=0.9)
cbar = plt.colorbar(scatter, ax=ax, ticks=range(10))
cbar.set_label("Last Digit of Vortex Value")

# --- Animation Function ---
def animate(frame):
    x_jittered = x_positions + np.sin((frame + y_positions_base) * 0.15) * 1.5
    y_shifted = (y_positions_base + frame) % (y_positions_base.max() + 1)
    scatter.set_offsets(np.c_[x_jittered, y_shifted])
    return scatter,

ani = animation.FuncAnimation(fig, animate, frames=200, interval=30, blit=True, repeat=True)

# --- Add Interactive Hover ---
cursor = mplcursors.cursor(scatter, hover=True)
@cursor.connect("add")
def on_hover(sel):
    idx = sel.index
    stock_id = y_positions_base[idx] // 2 * sample_rate  # map back to original stock index
    digit_idx = x_positions[idx]
    value = vortex_values[idx]
    sel.annotation.set(text=f"Stock ID: {stock_id}\nDigit Index: {digit_idx}\nVortex Value: {value}")
    sel.annotation.get_bbox_patch().set_alpha(0.9)

plt.show()