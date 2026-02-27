# Employee Feedback Dataset
import pandas as pd

data = {
    'employee_id' : [101, 102, 103, 104,105,106,107,108,109,110],
    'department' : ['HR', 'Engineering', None, 'Sales','Finance','IT','Operations',None,'Customer Service','Legal'],
    'feedback' : ['Great work!', 'Need improvement', None,' ','Bad','Average','Good','Needs improvement',None,'Bad'],
    'ratings' : [5,3,None,4,2,4,5,3,None,2],
    'manager_comments' : ['Great job!', 'Need improvement', None, 'Good work!','Bad work!','N/A','Good work','Needs improvement',None,'Not Sure'],
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)
print('Missing values before handling:', df.isna().sum())

# Handling Missing Values
# Fill missing department with 'Unknown'
df['department'].fillna('Unknown', inplace=True)

# Fill missing feedback with 'No Feedback'
df['feedback'].replace(' ', 'No Feedback', inplace=True)
df['feedback'].fillna('No Feedback', inplace=True) 

# Fill missing ratings with the average rating
df['ratings'].fillna(df['ratings'].mean(), inplace=True)

# Fill missing manager_comments with 'No Comments'
df['manager_comments'].fillna('No Comments', inplace=True)
print("\nDataFrame after handling missing values:")
print(df)
print('Missing values after handling:', df.isna().sum())

