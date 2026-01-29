import pandas as pd

data = {
    'Player': ['Rohit Sharma', 'Virat Kohli', 'Hardik Pandya',
               'Ravindra Jadeja', 'MS Dhoni', 'KL Rahul'],
    'Runs': [58, 99, 45, 0, 79, 0],
    'Wickets': [2, 0, 3, 4, 0, 3]
}

df = pd.DataFrame(data)

print(df)