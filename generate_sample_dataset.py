# generate_sample_dataset.py
import random
import csv
import os
import numpy as np

os.makedirs("data", exist_ok=True)
filename = "data/sample_social_media_profiles.csv"

def make_fake():
    # Typical bot: lots of following, few followers, few posts, short account age
    followers = max(0, int(random.gauss(50, 30)))
    following = max(0, int(random.gauss(1200, 400)))
    posts = max(0, int(random.gauss(3, 5)))
    age = max(1, int(random.gauss(60, 100)))
    bio_len = max(0, int(random.gauss(10, 8)))
    verified = 0
    avg_likes = max(0, abs(random.gauss(1, 2)))
    avg_comments = max(0, abs(random.gauss(0.2, 0.5)))
    has_url = 1 if random.random() < 0.8 else 0
    freq = max(0.01, random.gauss(0.5, 0.5))
    return [followers, following, posts, age, bio_len, verified, avg_likes, avg_comments, has_url, freq, "Fake"]

def make_genuine():
    followers = max(0, int(random.gauss(2000, 3500)))
    following = max(0, int(random.gauss(450, 300)))
    posts = max(0, int(random.gauss(350, 400)))
    age = max(1, int(random.gauss(1200, 600)))
    bio_len = max(0, int(random.gauss(80, 50)))
    verified = 1 if random.random() < 0.05 else 0
    avg_likes = max(0, abs(random.gauss(120, 400)))
    avg_comments = max(0, abs(random.gauss(10, 50)))
    has_url = 1 if random.random() < 0.4 else 0
    freq = max(0.1, random.gauss(3, 2))
    return [followers, following, posts, age, bio_len, verified, avg_likes, avg_comments, has_url, freq, "Genuine"]

rows = []
for i in range(5000):
    if random.random() < 0.45:
        rows.append(make_fake())
    else:
        rows.append(make_genuine())

with open(filename, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "followers_count","following_count","posts_count","account_age_days",
        "bio_length","verified","avg_likes","avg_comments","has_url",
        "posting_frequency_per_week","account_type"
    ])
    writer.writerows(rows)

print(f"Generated {filename}")
