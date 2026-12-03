# Spam Message Detection System

## Project Description

A Django-based web application that detects spam messages using Machine Learning and BERT. Users can submit messages and receive predictions classifying them as spam or ham.

The system uses BERT to generate text embeddings and Logistic Regression to classify messages.

## Features

- User registration and login
- Separate admin and user dashboards
- Spam message detection
- BERT-based text feature extraction
- Logistic Regression classification
- User prediction history
- Admin can view registered users
- Admin can view all prediction results

## Machine Learning Approach

The project uses the following workflow:

1. Load and preprocess the spam message dataset.
2. Encode the message labels using LabelEncoder.
3. Split the dataset into training and testing sets (80:20).
4. Generate text embeddings using pretrained BERT (`bert-base-uncased`).
5. Train a Logistic Regression classifier using the generated embeddings.
6. Evaluate the model using accuracy.
7. Save the trained model and label encoder using Joblib.

## Technologies Used

- Python
- Django
- MySQL
- PyTorch
- Hugging Face Transformers
- BERT (`bert-base-uncased`)
- Scikit-learn
- Pandas
- Joblib
- HTML and CSS

## Project Structure

```text
Spam-Message-Detection-System/
│
├── spammsgdetection/
├── myapp/
├── templates/
├── media/
├── spam_ham_2000.csv
├── sentiment_model.pkl
├── sentiment_encoder.pkl
├── manage.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/thansimali777-dot/spam-message-detection.git
cd spam-message-detection
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root and configure the following:

```env
SECRET_KEY=your_django_secret_key
DB_NAME=spammsgdetection
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
```

### 6. Create the MySQL Database

Create a MySQL database named:

```sql
CREATE DATABASE spammsgdetection;
```

### 7. Apply Migrations

```bash
python manage.py migrate
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open the application at:

`http://127.0.0.1:8000/`

## Dataset and Model Files

- `spam_ham_2000.csv` – Dataset used for training and testing.
- `sentiment_model.pkl` – Saved Logistic Regression classification model.
- `sentiment_encoder.pkl` – Saved label encoder.

The pretrained BERT model is downloaded from Hugging Face when required.

## Author

**Thansim Ali N**

GitHub: [thansimali777-dot](https://github.com/thansimali777-dot)
