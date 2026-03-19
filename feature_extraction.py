import re
import tldextract

def extract_features(url):
    features = []

    # 1. URL length
    features.append(len(url))

    # 2. Check HTTPS
    features.append(1 if "https" in url else 0)

    # 3. Count dots
    features.append(url.count("."))

    # 4. Check for suspicious words
    suspicious_words = ["login", "verify", "bank", "secure", "account"]
    features.append(1 if any(word in url.lower() for word in suspicious_words) else 0)

    # 5. Domain length
    ext = tldextract.extract(url)
    domain_length = len(ext.domain)
    features.append(domain_length)

    return features