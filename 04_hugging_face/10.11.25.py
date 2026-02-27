# tokenization
from transformers import AutoTokenizer
tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
input = 'The quaterly sales report exceeded expectations artificially.'

# wordpiece tokenization
tokens = tokenizer.tokenize(input)

tokens

[
    'the',
    'quaterly',
    'sales',    
    'report',
    'exceeded',
    'expectations',
    'artificially',
]

input_ids = tokenizer.convert_tokens_to_ids(tokens)
input_ids
print(input_ids)

print(50*'=')


# encoding
encoding = tokenizer(input)
print(encoding)

print(encoding['input_ids'])
print(tokenizer.convert_ids_to_tokens(encoding['input_ids']))

print(50*'=')


# decoding
decoded_text = tokenizer.decode(input_ids)
print(decoded_text)  # The quaterly sales report exceeded expectations artificially.

print(50*'=')


# handling miltiple inputs / sentences (batch encoding)
input_ids = [
    'The quaterly sales report exceeded expectations artificially.',
    'I love using AI.'
]

encoded_inputs = tokenizer(input_ids,padding=True)
print(encoded_inputs)

print(50*'=')


# truncation
inputs = [
    'The quaterly sales report exceeded expectations artificially.',
    'I love using AI.'
]
encoded_inputs = tokenizer(inputs, truncation=True, max_length=8, padding=True)
print(encoded_inputs)

print(50*'=')


from transformers import AutoTokenizer
tokenizer = AutoTokenizer.from_pretrained("openai-community/gpt2")

input = 'The quaterly sales report exceeded expectations artificially.'
# wordpiece tokenization
tokens = tokenizer.tokenize(input)

tokens