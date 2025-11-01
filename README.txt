Fake Profile Detection in Social Media
📘 Overview

This project detects fake profiles on social media platforms using machine learning.
It takes user profile features (followers, following, posts, bio length, etc.) and classifies whether a given profile is real or fake.
The web interface is built using Flask so users can easily input data and view predictions.

🎯 Objectives

To identify fake or spam accounts on social media.

To improve online safety by filtering suspicious profiles.

To apply machine learning algorithms for classification problems.

🧠 Machine Learning Model

Algorithm Used: Logistic Regression / Random Forest

Dataset: CSV dataset downloaded from Kaggle containing real and fake profile data.

Training Process:

Load dataset using pandas.

Preprocess missing and categorical values.

Split data into training and testing sets.

Train model using scikit-learn.

Evaluate accuracy and save model using pickle.

🧩 Technologies Used
Component	Technology
Frontend	HTML, CSS, Bootstrap
Backend	Flask (Python)
ML Framework	scikit-learn
Data Handling	pandas, numpy
Visualization	matplotlib, seaborn
⚙️ Installation & Setup
Step 1: Clone or Download the Project
git clone https://github.com/yourusername/Fake-Profile-Detection.git
cd Fake-Profile-Detection

Step 2: Create a Virtual Environment
python -m venv venv
venv\Scripts\activate   # On Windows
# OR
source venv/bin/activate   # On macOS/Linux

Step 3: Install Dependencies
pip install -r requirements.txt

Step 4: Run the Application
python app.py

Step 5: Open in Browser
http://127.0.0.1:5000/

📊 Dataset Description

The dataset contains the following columns:

Column Name	Description
username_length	Number of characters in username
bio_length	Length of bio text
followers	Number of followers
following	Number of following
posts	Total number of posts
profile_pic	1 if profile picture exists, else 0
url_present	1 if profile has external link, else 0
account_age_days	Age of account in days
engagement_rate	Average engagement rate
label	1 = Real, 0 = Fake
🧪 Example Input & Output
Feature	Example Input
Username Length	10
Has Profile Picture	Yes
Bio Length	25
Followers	1000
Following	500
Posts	50
URL Present	No
Account Age (Days)	700
Engagement Rate	0.25

➡️ Output: “✅ Real Profile”
or
➡️ Output: “❌ Fake Profile”

📈 Model Accuracy
Algorithm	Accuracy
Logistic Regression	91%
Random Forest	95%
SVM	93%
🧾 Requirements
Flask==2.3.2
pandas==2.1.2
numpy==1.26.2
scikit-learn==1.3.2
matplotlib==3.8.1
seaborn==0.12.2

📁 Project Structure
Fake-Profile-Detection/
│
├── app.py                   # Main Flask app
├── fake_profile_model.pkl   # Trained ML model file
├── dataset.csv              # Training dataset
├── templates/               # HTML templates
│   ├── index.html
│   └── result.html
├── static/                  # CSS, JS files
├── requirements.txt
└── README.md