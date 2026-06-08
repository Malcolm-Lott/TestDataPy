import matplotlib.pyplot as plt

def vortex_map(a: int, b: int) -> int:
    """
    Computes the vortex mapping for a number 'a' with multiplier 'b'.
    """
    digits = [int(d) for d in str(a)]
    distributed = [b * d for d in digits]
    flat = ''.join(str(x) for x in distributed)
    result = ''
    carry = 0
    for ch in flat:
        val = int(ch) + carry
        if val >= 10:
            carry = val // 10
            val %= 10
        else:
            carry = 0
        result += str(val)
    if carry:
        result += str(carry)
    return int(result)

# --- Configuration ---
b = 9                   # Multiplier
start = 10              # Start of input domain
end = 10000             # End of input domain (large range for good visualization)

# Generate data
inputs = list(range(start, end + 1))
outputs = [vortex_map(a, b) for a in inputs]

# Color by last digit of mapped value
colors = [v % 10 for v in outputs]

# --- Plotting ---
plt.figure(figsize=(14,8))
scatter = plt.scatter(inputs, outputs, c=colors, cmap='viridis', s=5, alpha=0.7)

plt.title(f"Vortex Map Visualization (Inputs {start}-{end}, b={b})", fontsize=16)
plt.xlabel("Input Domain (a)", fontsize=12)
plt.ylabel("Mapped Domain V(a, b)", fontsize=12)
plt.yscale('log')          # Log scale for better visualization
plt.grid(True, alpha=0.3)
plt.colorbar(scatter, label="Last Digit of Mapped Value")

plt.tight_layout()
plt.show()