import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import pickle
import os
import re

# --------------------------------------------------------
# TEXT CLEANING FUNCTION (NEW)
# --------------------------------------------------------
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+", "", text)        # remove links
    text = re.sub(r"[^a-zA-Z ]", "", text)            # keep only letters
    text = re.sub(r"\s+", " ", text)                  # remove extra spaces
    return text.strip()

# --------------------------------------------------------
# LOAD DATA
# --------------------------------------------------------
fake = pd.read_csv("Fake.csv")
true = pd.read_csv("True.csv")

fake["label"] = 0
true["label"] = 1

data = pd.concat([fake, true])
data = data.sample(frac=1).reset_index(drop=True)

# --------------------------------------------------------
# CLEAN TEXT (NEW)
# --------------------------------------------------------
data["text"] = data["text"].apply(clean_text)

X = data["text"]
y = data["label"]

# --------------------------------------------------------
# IMPROVED TF-IDF (NEW)
# --------------------------------------------------------
vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=50000,
    ngram_range=(1, 2)  # unigrams + bigrams
)

X = vectorizer.fit_transform(X)

# --------------------------------------------------------
# TRAIN-TEST SPLIT
# --------------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# --------------------------------------------------------
# IMPROVED LOGISTIC REGRESSION (NEW)
# --------------------------------------------------------
model = LogisticRegression(
    max_iter=2000,
    C=2,
    class_weight="balanced",
    n_jobs=-1
)

model.fit(X_train, y_train)

# --------------------------------------------------------
# PRINT ACCURACY
# --------------------------------------------------------
preds = model.predict(X_test)
acc = accuracy_score(y_test, preds)
print("Accuracy:", acc)

# --------------------------------------------------------
# SAVE MODEL (SAME AS BEFORE)
# --------------------------------------------------------
model_dir = "model"
if not os.path.exists(model_dir):
    os.makedirs(model_dir)

pickle.dump(model, open(f"{model_dir}/model.pkl", "wb"))
pickle.dump(vectorizer, open(f"{model_dir}/vectorizer.pkl", "wb"))

print("Model training completed successfully🔥")