import matplotlib.pyplot as plt

sizes=[15, 30, 45, 10] 
labels=['Python', 'C++', 'Ruby', 'Java']

plt.pie(sizes, labels=labels, startangle=90, autopct='%1.1f%%')

plt.legend(title='Languages', loc='upper right')
plt.title('Programming Language Popularity')
plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
plt.tight_layout()

plt.show()
