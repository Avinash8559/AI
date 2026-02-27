# to chech the review is positive or negative  // Sentiment Analysis
# 0-negative
# 1-neutral
# 2-positive

from transformers import pipeline

sentimernt_analysis = pipeline('sentiment-analysis', model='distilbert-base-uncased-finetuned-sst-2-english')

str = 'I love learning AI!'

output = sentimernt_analysis(str)
print(output)


from transformers import pipeline

sentiment = pipeline("sentiment-analysis",model="cardiffnlp/twitter-roberta-base-sentiment")

sentiment("I love learning AI!")
print(output)



# batch sentiment analysis
test_list = [
    "I love programming.",
    "I hate bugs in my code.",
    "Debugging is so much fun!",
    "I am frustrated with this error."
]
batch_output = sentiment(test_list)
print(batch_output)
 
for text, result in zip(test_list, batch_output):
    print(f"Text: {text} \n=> Sentiment: {result['label']}, Score: {result['score']:.4f}")

print(50*"=")

for text, result in zip(test_list, batch_output):
    if result['label'] == 'LABEL_0':
        print(f"Text: {text} \n=> Sentiment: Negative, Score: {result['score']:.4f}")
    elif result['label'] == 'LABEL_1':
        print(f"Text: {text} \n=> Sentiment: Neutral, Score: {result['score']:.4f}")
    else:
        print(f"Text: {text} \n=> Sentiment: Positive, Score: {result['score']:.4f}")