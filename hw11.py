#!/usr/bin/env python3

class Alphabet:
    def __init__(self, lang, letters):
        self.lang = lang
        self.letters = letters

    def print(self):
        print(self.letters)

    def letters_num(self):
        return len(self.letters)


class EngAlphabet(Alphabet):
    _letters_num = 26

    def __init__(self):
        super().__init__("En", list("abcdefghijklmnopqrstuvwxyz"))

    def s_en_letter(self, letter):
        return letter.lower() in self.letters

    def letters_num(self):
        return self._letters_num

    @staticmethod
    def example():
        return "Hello, my name is John."


eng_alphabet = EngAlphabet()
eng_alphabet.print()
print(eng_alphabet.letters_num())
print(eng_alphabet.s_en_letter("F"))
print(eng_alphabet.s_en_letter("Щ"))
print(EngAlphabet.example())
