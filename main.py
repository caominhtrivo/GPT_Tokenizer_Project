from utils.tokenizer import Tokenizer
with open("rawdata/data.txt", 'r', encoding='utf-8') as file:
    text = file.read()
sample_text = "Anh sẽ ném trụi hết cây xoài nhà em!"
tokenizer_object = Tokenizer(text_data=text)
encoded_indices = tokenizer_object.encode(sample_text)
print(f"Original text: {sample_text}")
print(f"Encoded: {encoded_indices}")
decoded_text = tokenizer_object.decode(encoded_indices)
print(f"Decoded: {decoded_text}")
