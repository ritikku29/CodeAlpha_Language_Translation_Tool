from deep_translator import GoogleTranslator

text = input("Enter text: ")
target = input("Enter target language (e.g. hi, en, fr): ")

translated = GoogleTranslator(source="auto", target=target).translate(text)

print("\nTranslated Text:")
print(translated)

 