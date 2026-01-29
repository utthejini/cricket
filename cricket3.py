import pandas as pd
import matplotlib.pyplot as plt

data = {
    'Player': ['Rohit Sharma', 'Virat Kohli', 'Hardik Pandya',
               'Ravindra Jadeja', 'MS Dhoni', 'KL Rahul'],
    'Runs': [58, 99, 45, 0, 79, 0]
}

df = pd.DataFrame(data)

print(df)

# Bar chart
plt.bar(df['Player'], df['Runs'])
plt.xlabel('Players')
plt.ylabel('Runs')
plt.title('Runs scored by Players')
plt.show()