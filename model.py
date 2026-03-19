import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle
import random

# Generate better training data
data = []

for i in range(200):
    url_length = random.randint(10, 120)
    https = random.choice([0, 1])
    dots = random.randint(1, 6)
    suspicious = random.choice([0, 1])
    domain_length = random.randint(3, 15)

    # Smarter rule for labeling
    label = 1 if (https == 0 and suspicious == 1) or url_length > 70 else 0

    data.append([url_length, https, dots, suspicious, domain_length, label])

df = pd.DataFrame(data, columns=[
    "url_length", "https", "dots", "suspicious", "domain_length", "label"
])

X = df.drop("label", axis=1)
y = df["label"]

model = RandomForestClassifier()
model.fit(X, y)

with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Improved model trained!")