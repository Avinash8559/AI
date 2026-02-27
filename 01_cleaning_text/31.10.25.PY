import re
review = "One of the best institutes in India 🇮🇳🏆. Friendly environment 😊, quality training 📘, and excellent placement guidance 💼🚀."

cleared_review = re.sub(r'^[\x00-\x7F]+','',review)

print(cleared_review)

 


# removing Emojis from Text

import re
review = "One of the best institutes in India 🇮🇳🏆. Friendly environment 😊, quality training 📘, and excellent placement guidance 💼🚀."

emoji_pattern = re.compile(
    "["
    "\U0001F600-\U0001F64F"  # emoticons
    "\U0001F300-\U0001F5FF"  # symbols & pictographs
    "\U0001F680-\U0001F6FF"  # transport & map symbols
    "\U0001F1E0-\U0001F1FF"  # flags
    "]+",
    flags=re.UNICODE
)

cleared_review = emoji_pattern.sub('', review)

print(cleared_review)




# removing special characters from text

review = "Movie was awesome!! I loved it @ the first sight. #MustWatch :)"

cleaned_review = re.sub(r'[^a-zA-Z0-9\s]', '', review)

print(cleaned_review)



# remove extra spaces

str = "This   is    a   sample    text   with   irregular   spacing."

cleaned_text = re.sub(r'\s+', ' ', str).strip()

print(cleaned_text)




# Combined Text Cleaning Function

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

raw_text = "Check out this link: https://example.com 😊! It's one of the best resources @ 2024!!    "

cleaned_text = clean_text(raw_text)

print(cleaned_text)