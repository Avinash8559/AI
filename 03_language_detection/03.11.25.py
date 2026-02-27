# language detection
import pandas as pd
from langdetect import detect
data  = {
    'ticket_id':[101,102,103,104,105],
    'message':[
        "I cant log in to my account.",                     # English
        "No puedo acceder a mi cuenta.",                    # Spanish
        "Je ne peux pas accéder à mon compte.",             # French 
        "Ich kann mich nicht in mein Konto einloggen.",     # German      
        "My payent was processed twice, please help."       # English
    ]
}
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)



def detect_language(message):
    try:
        return detect(message)
    except:
        return "Unknown"

df['language'] = df['message'].apply(detect_language)
print("\nDataFrame with Detected Languages:")
print(df)   

df_en = df[df['language'] == 'en']
print("\nDataFrame with English Messages:") 
print(df_en)
