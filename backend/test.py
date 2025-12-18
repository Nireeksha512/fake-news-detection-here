import pickle

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Test 2 lines (one fake, one real)
fake_news = "Breaking: Government approves free WiFi for entire India, effective from tomorrow."
real_news = "The Prime Minister delivered a speech on economic reforms today."

for text in [fake_news, real_news]:
    x = vectorizer.transform([text])
    y = model.predict(x)[0]
    print(text, "->", y)