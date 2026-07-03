import matplotlib.pyplot as plt

# Simulate 4 years of data (48 points total)
# Let's say your 4-year arrays look like this combined:
all_interest = [4311, 3894, 4311, 3911, 4042, 3911, 4042, 3772, 3651, 3772, 3651, 3503] * 4
months_labels = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'] * 4
print(len(all_interest), len(months_labels))
# 1. Create a continuous number line for the X-axis (0 to 47)
x_indices = list(range(len(all_interest)))

fig, ax = plt.subplots(figsize=(15, 5))

# 2. Plot using the continuous numbers so the line only moves FORWARD
ax.plot(x_indices, all_interest, marker='o', color='tab:blue')

# 3. Customizing the Grid and Zoom
ax.set_ylim(3300, 4500)
ax.set_yticks(range(3500, 4400, 100))
ax.grid(True, linestyle='--', alpha=0.5)

# 4. Optional: Only show month labels every few steps so it's not crowded
ax.set_xticks(x_indices)
ax.set_xticklabels(months_labels, rotation=45, fontsize=8)

ax.set_title("4-Year Continuous Interest Trend")
# plt.show()