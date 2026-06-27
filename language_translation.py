from deep_translator import GoogleTranslator

print("Supported Languages")
print("en - English")
print("hi - Hindi")
print("te - Telugu")
print("ta - Tamil")
print("kn - Kannada")
print("ml - Malayalam")
print("mr - Marathi")
print("bn - Bengali")
print("gu - Gujarati")
print("pa - Punjabi")
print("or - Odia")
print("as - Assamese")
print("ur - Urdu")
print("sa - Sanskrit")
print()

text = input("Enter text: ")

source = input("Enter source language code: ")
target = input("Enter target language code: ")

translated = GoogleTranslator(
    source=source,
    target=target
).translate(text)

print("\nTranslated Text:")
print(translated)