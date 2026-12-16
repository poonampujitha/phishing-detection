# Phishing URL Detection System

A Machine Learning-based web application that analyzes URLs and identifies potentially phishing or legitimate websites using URL-based and website-based features.

## Overview

Phishing attacks use deceptive websites and URLs to trick users into revealing sensitive information such as login credentials, banking details, and personal data.

This project aims to identify potentially malicious URLs using Machine Learning.

The application extracts 30 features from a submitted URL and uses a trained Gradient Boosting Classifier to predict whether the website is potentially phishing or legitimate.

Users can submit a URL through a Flask-based web interface and receive a prediction.

## Key Features

- **URL Analysis:** Accepts URLs for phishing detection.
- **Feature Extraction:** Extracts 30 URL and website-related security features.
- **Machine Learning Classification:** Uses a Gradient Boosting Classifier.
- **Website Analysis:** Examines URL structure, domain information, redirects, hyperlinks, and website characteristics.
- **Prediction:** Classifies URLs based on the trained model.
- **Web Interface:** Provides a simple interface for submitting URLs and viewing predictions.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend | Flask |
| Machine Learning | Scikit-learn |
| ML Algorithm | Gradient Boosting Classifier |
| Data Processing | NumPy, Pandas |
| Feature Extraction | BeautifulSoup, Requests, WHOIS |
| Dataset | CSV |

## Machine Learning Approach

The project follows a machine learning classification workflow.

1. **Dataset Loading:** Loads the phishing URL dataset from `phishing.csv`.
2. **Data Preparation:** Separates input features and target labels.
3. **Model Training:** Trains a Gradient Boosting Classifier.
4. **Model Serialization:** Saves the trained model using Pickle.
5. **Feature Extraction:** Extracts 30 features from the submitted URL.
6. **Prediction:** Passes the extracted features to the trained classifier.
7. **Result Display:** Displays the prediction through the Flask application.

### Algorithm Used

**Gradient Boosting Classifier**

The model is configured with:
- Number of estimators: 100
- Learning rate: 0.1
- Maximum depth: 3

## Features Used for Detection

The application extracts 30 features, including:

- IP address usage
- URL length
- URL shortening services
- Special characters
- URL redirection
- Prefix and suffix patterns
- Number of subdomains
- HTTPS usage
- Domain registration length
- Favicon information
- Non-standard ports
- External resource requests
- Anchor URL characteristics
- Links in script tags
- Form handler characteristics
- Email-related information
- Abnormal URL characteristics
- Website forwarding
- Status bar customization
- Right-click disabling
- Popup windows
- Iframe redirection
- Domain age
- DNS information
- Website traffic
- PageRank
- Search engine indexing
- Links pointing to the page
- Statistical URL and IP checks

## Project Structure

```text
phishing-detection/
│
├── app.py
├── feature.py
├── train_model.py
├── requirements.txt
├── phishing.csv
│
├── pickle/
│   └── model.pkl
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── .gitignore
├── LICENSE
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/phishing-detection.git
```

### 2. Navigate to the project directory

```bash
cd phishing-detection
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

On macOS/Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Train the machine learning model

```bash
python train_model.py
```

Ensure the generated model is placed at:

```text
pickle/model.pkl
```

The current training script saves `model.pkl` in the project root, whereas the Flask application loads it from the `pickle` directory. Adjust the training script or move the generated file before running the application.

### 6. Run the application

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000/
```

## Application Workflow

```text
        User submits URL
                |
                v
       Flask Web Application
                |
                v
        Feature Extraction
                |
                v
      Extract 30 Features
                |
                v
       Trained ML Model
                |
                v
       Gradient Boosting
                |
                v
       Prediction Result
                |
                v
        Display on Website
```

## Limitations

- Detection accuracy depends on the quality and coverage of the training dataset.
- Some website-based features depend on external services and network availability.
- Newly created phishing websites may not always be identified correctly.
- Website behavior and content can change over time.
- A classification result should not be treated as a guarantee that a website is safe.

## Future Improvements

- Improve feature extraction reliability and error handling.
- Evaluate additional machine learning algorithms.
- Add model evaluation metrics and explainable predictions.
- Improve the user interface and visualization of detection results.
- Integrate additional threat intelligence sources.
- Deploy the application to a cloud platform.
- Develop a browser extension for real-time URL analysis.

## Security Disclaimer

This project is developed for educational and research purposes.

Predictions are based on extracted features and a trained machine learning model. The application should not be considered a complete security solution. Avoid submitting sensitive or private URLs.

## Author

**YOUR NAME**

GitHub: https://github.com/YOUR_USERNAME

---

If you find this project useful, consider giving the repository a star!
