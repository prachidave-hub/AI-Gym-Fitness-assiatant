from google import genai

client = genai.Client(api_key="AQ.Ab8RN6JW57X8_pMzHZsWOvx-hJejTZG85rF2ilSPcj6WSXKfeQ")

for model in client.models.list():
    print(model.name)