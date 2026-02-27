import pandas as pd
data = {'Name': ['Alice', 'Bob', 'Charlie', 'David'],
        'Age': [24, 27, 22, 32],
        'City': ['New York', 'Los Angeles', 'Chicago', 'Houston']}

df = pd.DataFrame(data)
print(df)




import pandas as pd
import re
from bs4 import BeautifulSoup
from tqdm import tqdm

# load dataset
data_frame = pd.read_csv('IMDB Dataset.csv.zip')

print(data_frame)

print(data_frame.head(10))

def clean_text(text):
    text = re.sub(r'http\S+|wwwS+', '', text)  # Remove URLs
    text = re.sub(r'^[\x00-\x7F]+','',text)   # Remove non-ASCII characters
    emoji_pattern = re.compile(
        "["
        "\U0001F600-\U0001F64F"  # emoticons
        "\U0001F300-\U0001F5FF"  # symbols & pictographs
        "\U0001F680-\U0001F6FF"  # transport & map symbols
        "\U0001F1E0-\U0001F1FF"  # flags
        "]+",
        flags=re.UNICODE
    )
    text = emoji_pattern.sub('', text)  # Remove emojis
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)  # Remove special characters
    text = re.sub(r'\s+', ' ', text).strip()  # Remove extra spaces
    return text


# apply cleaning with progress bar
tqdm.pandas(desc="Cleaning Reviews")
data_frame['cleaned_review'] = data_frame['review'].progress_apply(clean_text)

# apply the cleaning without tqdm
data_frame['cleaned_review'] = data_frame['review'].apply(clean_text)

print(data_frame.loc[0, 'cleaned_review'])

print(data_frame[['review', 'cleaned_review']].head(10))
data_frame.to_csv('IMDB_Cleaned_Reviews_DataSet.csv', index=False)

print("Text cleaning completed and saved to 'IMDB_Cleaned_Reviews_DataSet.csv'")