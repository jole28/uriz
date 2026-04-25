# Function that returns the sentiment of a text using TextBlob and coloring answer with colorama
from textblob import TextBlob
from colorama import Fore, Style, init

init(autoreset=True)

def analyze_sentiment(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        return "Pozitivan tekst", Fore.GREEN
    elif polarity < 0:
        return "Negativan tekst", Fore.RED
    else:
        return "Neutralan tekst", Fore.YELLOW


while True:
    user_input = input("Unesite tekst ili 'exit' za kraj: ")

    if user_input.lower() == "exit":
        print("Program je završen.")
        break

    result, color = analyze_sentiment(user_input)
    print(color + result + Style.RESET_ALL)
