import matplotlib.pyplot as plt
import numpy as np
import random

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

# --- Mock Data: Post Categories and Attention Times ---
categories = ["News", "Sports", "Tech", "Entertainment", "Science", "Lifestyle", "Finance"]
attention_times = {cat: [random.randint(1, 500) for _ in range(10)] for cat in categories}

# --- Compute vortex values ---
multiplier = 9
category_labels = []
vortex_values = []

for cat, times in attention_times.items():
    for t in times:
        v = vortex_map(t, multiplier)
        category_labels.append(cat)
        vortex_values.append(v)

# --- Prepare for plotting ---
category_to_x = {cat: i for i, cat in enumerate(categories)}
x_positions = np.array([category_to_x[cat] for cat in category_labels])
y_positions = np.array(vortex_values)

# Normalize colors for visualization
colors = (y_positions - y_positions.min()) / (y_positions.max() - y_positions.min())

# --- Plot ---
plt.figure(figsize=(12, 7))
scatter = plt.scatter(x_positions, y_positions, c=colors, cmap='plasma', s=100, edgecolor='k', alpha=0.8)
plt.xticks(list(category_to_x.values()), list(category_to_x.keys()))
plt.xlabel("Post Categories")
plt.ylabel("Vortex Value (Attention Encoding)")
plt.title("Post Categories vs Attention Time (Vortex Mapping)")
plt.colorbar(scatter, label="Normalized Vortex Value")
plt.grid(True, alpha=0.3)
plt.show()