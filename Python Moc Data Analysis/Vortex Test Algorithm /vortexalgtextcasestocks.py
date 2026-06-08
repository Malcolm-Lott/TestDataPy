import matplotlib.pyplot as plt
import matplotlib.animation as animation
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

# --- Layered Vortex Function ---
def vortex_layers(a: int, b: int):
    digits = [int(d) for d in str(a)]
    distributed = [b * d for d in digits]
    flat_digits = [int(d) for x in distributed for d in str(x)]
    
    layers = [flat_digits.copy()]
    current = flat_digits.copy()
    
    while len(current) > 1:
        new_layer = []
        carry = 0
        for d in current:
            val = d + carry
            if val >= 10:
                carry = val // 10
                val %= 10
            else:
                carry = 0
            new_layer.append(val)
        if carry:
            new_layer.append(carry)
        layers.append(new_layer.copy())
        current = new_layer
    return layers

# --- Mock Financial Dataset ---
random.seed(42)
num_stocks = 5000
stock_prices = [random.randint(10, 10000) for _ in range(num_stocks)]
stock_ids = [f"STK{i:04}" for i in range(num_stocks)]

# Apply vortex map
b = 9
mapped_prices = [vortex_map(price, b) for price in stock_prices]

# --- Macro Scatter Plot ---
plt.figure(figsize=(14,6))
colors = [v % 10 for v in mapped_prices]  # color by last digit
plt.scatter(stock_prices, mapped_prices, c=colors, cmap='viridis', s=10, alpha=0.6)
plt.title("Vortex Map Applied to Mock Stock Prices", fontsize=16)
plt.xlabel("Original Stock Price", fontsize=12)
plt.ylabel("Vortex-Mapped Value", fontsize=12)
plt.yscale('log')
plt.colorbar(label="Last Digit of Vortex Value")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# --- Layered Vortex Animation for Multiple Stocks ---
num_animate = 5  # number of stocks to animate
example_stocks = stock_prices[:num_animate]

# Create layers for each stock
stock_layers_list = [vortex_layers(a, b) for a in example_stocks]
max_len = max(max(len(l) for l in layers) for layers in stock_layers_list)
max_layers = max(len(layers) for layers in stock_layers_list)

fig, ax = plt.subplots(figsize=(10, 10))
ax.set_xlim(-1, max_len)
ax.set_ylim(-max_layers-1, 1)
ax.axis('off')

# Prepare scatter plots for each layer
scatters = []
for stock_idx, layers in enumerate(stock_layers_list):
    for i, layer in enumerate(layers):
        y = [-i - stock_idx*0.5] * len(layer)  # offset each stock slightly
        x = list(range(len(layer)))
        scat = ax.scatter(x, y, s=200, c=layer, cmap='viridis', alpha=0.5)
        scatters.append(scat)

def animate(frame):
    for scat in scatters:
        scat.set_alpha(0.05)
    for stock_idx, layers in enumerate(stock_layers_list):
        if frame < len(layers):
            scatters[stock_idx*max_layers + frame].set_alpha(1.0)
    return scatters

ani = animation.FuncAnimation(fig, animate, frames=max_layers, interval=700, repeat=True)
plt.show()