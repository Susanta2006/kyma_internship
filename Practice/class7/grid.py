import matplotlib.pyplot as plt

x=[1,2,3,4,8]
y1=[10,20,25,30,35]
y2=[15,25,30,35,40]
y3=[20,39,35,40,45]
plt.plot(x,y1, color='green', marker='o', linestyle='-', linewidth=2, markersize=5)
plt.plot(x,y2, color='blue', marker='s', linestyle='--', linewidth=2, markersize=5)
plt.plot(x,y3, color='red', marker='^', linestyle=':', linewidth=2, markersize=5)
plt.legend(['Series 1', 'Series 2', 'Series 3'])
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.grid(True)
plt.tight_layout()
plt.title('Grid Example')

plt.show()