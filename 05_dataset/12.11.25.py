# datSet loading
from datasets import load_dataset
import pandas as pd 

dataset = load_dataset("imdb")
print(dataset)

training_dataset = pd.DataFrame(dataset['train'])
print(training_dataset)

first_record = training_dataset.iloc[1300].to_dict()
print(first_record)

small_training_dataset = dataset['train'].select(range(1000))
small_test_dataset = dataset['test'].select(range(200))
print(small_training_dataset)
print(small_test_dataset)

print(50*'=')


# preparing dataset for fine-tuning
from datasets import load_dataset, concatenate_datasets
import pandas as pd

dataset = load_dataset('imdb')
# TRAIN
train_first_5k = dataset['train'].select(range(5000))
train_last_5k = dataset['train'].select(
    range(len(dataset['train']) - 5000, len(dataset['train']))
)

# TEST
test_first_5k = dataset['test'].select(range(5000))
test_last_5k = dataset['test'].select(
    range(len(dataset['test']) - 5000, len(dataset['test']))
)


small_training_dataset = concatenate_datasets([train_first_5k, train_last_5k])
small_test_dataset = concatenate_datasets([test_first_5k, test_last_5k])

training_dataset.to_csv("imdb_train.csv", index=False)
print("CSV file saved as imdb_train.csv")

print(50*'=')


# Load a tokenizer
from transformers import AutoTokenizer
tokenizer = AutoTokenizer.from_pretrained('bert-base-uncased')


# Preprocess the dataset
def tokenize_func(records):
  return tokenizer(records['text'], padding='max_length', truncation=True)

tokenized_train_dataset = small_training_dataset.map(tokenize_func, batched=True)
tokenized_test_dataset = small_test_dataset.map(tokenize_func, batched=True)
print(tokenized_train_dataset)
print(tokenized_test_dataset)

print(50*'=')


# Setup training arguments
from transformers import TrainingArguments

training_args = TrainingArguments(
    output_dir = './results',
    eval_strategy = 'epoch',
    learning_rate=2e-5,
    num_train_epochs = 3,
    per_device_train_batch_size=16,
    per_device_eval_batch_size=16,
    weight_decay=0.01,
    report_to="none"
)
print(training_args)

print(50*'=')


# Load a pre-trained model
from transformers import AutoModelForSequenceClassification
model = AutoModelForSequenceClassification.from_pretrained('bert-base-uncased', num_labels=2)


from transformers import Trainer
trainer = Trainer(
    model = model,
    args = training_args,
    train_dataset = tokenized_train_dataset,
    eval_dataset = tokenized_test_dataset
)
trainer.train()
results = trainer.evaluate()
print(results)


print(50*'=')


# Save the fine-tuned model
model.save_pretrained('./fine-tuned-model')
tokenizer.save_pretrained('./fine-tuned-model')


# Load Original model for difference
from transformers import AutoModelForSequenceClassification, pipeline
model = AutoModelForSequenceClassification.from_pretrained('bert-base-uncased', num_labels=2)
sentiment_pipeline = pipeline('sentiment-analysis', model = model, tokenizer = tokenizer)

reviews = [
  "A beautifully crafted film with stunning visuals and a powerful emotional core.",
  "The storyline was weak, but the action sequences kept me entertained.",
]

results = sentiment_pipeline(reviews)
print(results)

print(50*'=')


from transformers import AutoModelForSequenceClassification, pipeline

model = AutoModelForSequenceClassification.from_pretrained('./fine-tuned-model')
tokenizer = AutoTokenizer.from_pretrained('./fine-tuned-model')
sentiment_pipeline = pipeline('sentiment-analysis', model = model, tokenizer = tokenizer)

reviews = [
  "A beautifully crafted film with stunning visuals and a powerful emotional core.",
]

results = sentiment_pipeline(reviews)
print(results)
