
class Tokenizer:
    def __init__(self, text):
        self.chars = sorted(set(text))

        self.stoi = {
            char: index
            for index, char in enumerate(self.chars)
        }

        self.itos = {
            index: char
            for char, index in self.stoi.items()
        }

    def encode(self, text):
        return [
            self.stoi[char]
            for char in text
            if char in self.stoi
        ]

    def decode(self, tokens):
        return "".join(
            self.itos[token]
            for token in tokens
        )


if __name__ == "__main__":
    with open("data.txt", "r", encoding="utf-8") as file:
        text = file.read()

    tokenizer = Tokenizer(text)

    encoded = tokenizer.encode("Hello")
    decoded = tokenizer.decode(encoded)

    print("Encoded:", encoded)
    print("Decoded:", decoded)
    print("Vocabulary size:", len(tokenizer.chars))
