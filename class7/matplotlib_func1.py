import matplotlib.pyplot as plt

fig, axs = plt.subplots(1, 2, figsize=(8, 3))

axs[0].plot([100, 29, 3], [52, 4, 6], color='blue', marker='o', linestyle='-', linewidth=2, markersize=8)
axs[0].set_title('simple Line')
axs[0].set_xlabel('X-axis')
axs[0].set_ylabel('Y-axis')

axs[1].plot([100, 94, 3], [1000, 300, 2], color='red', marker='s', linestyle='--', linewidth=2, markersize=8)
axs[1].set_title('simple Line 2')
axs[1].set_xlabel('X-axis')
axs[1].set_ylabel('Y-axis')

plt.tight_layout()
plt.show()
