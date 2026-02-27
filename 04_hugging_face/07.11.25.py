# text generation
from transformers import pipeline

text_generator = pipeline(
    "text-generation", 
    model="distilbert/distilgpt2",
    tokenizer="distilbert/distilgpt2",
    truncation=True
)

prompt = 'Today is rainy day in hyderabad'

generate_text = text_generator(
    prompt,
    max_new_tokens=100,
    num_return_sequences=2,
    do_sample=True,
    top_k=50,
    temperature=0.7
)


print(generate_text)




# question answering
from transformers import pipeline
qa_model = pipeline(
    "question-answering",
    model="distilbert-base-cased-distilled-squad",
    tokenizer="distilbert-base-cased-distilled-squad"
)   

question = "What is the capital of France?"
context = "France, officially the French Republic, is a country whose territory consists of metropolitan France in Western Europe and several overseas regions and territories. The capital of France is Paris."

result = qa_model(question=question, context=context)

print(f"Question: {question}")
print(f"Answer: {result['answer']}")
print(f"Score: {result['score']:.4f}")




# translation
from transformers import pipeline
translator = pipeline(
    "translation_en_to_fr",
    model="Helsinki-NLP/opus-mt-en-fr",
    tokenizer="Helsinki-NLP/opus-mt-en-fr"
)

prompt = 'Artificial Intelligence is transforming healthcare and education.'

result = translator(prompt)

print(f"Original Text: {prompt}")
print(f"Translated Text: {result[0]['translation_text']}")

