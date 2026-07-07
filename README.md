# Intelligent IT Ticket Auto-Resolution System

## Project Overview

This project is an AI-powered IT support ticket classification system. It automatically analyzes user-submitted IT issues, classifies them into categories such as Network, Hardware, or Software, and recommends an appropriate solution.

---

## Features

- Automatic ticket classification
- Suggests troubleshooting solutions
- User-friendly web interface
- Machine Learning based prediction

---

## Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- HTML
- CSS

---

## Project Structure

```
IT-Ticket-Auto-Resolution-System/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
│
├── dataset/
│   └── tickets.csv
│
├── model/
│   └── ticket_model.pkl
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── screenshots/
```

---

## Installation

Install dependencies

```
pip install -r requirements.txt
```

Run the application

```
python app.py
```

---

## Machine Learning Model

Random Forest Classifier with TF-IDF Vectorizer

---

## Dataset

The dataset contains IT support tickets with:

- Ticket Description
- Category
- Suggested Solution

---

## Screenshots

### Network Issue

![Network](screenshots/network.png)

### Hardware Issue

![Hardware](screenshots/hardware.png)

### Software Issue

![Software](screenshots/software.png)

---

## Future Improvements

- Deep Learning model
- OCR support for screenshots
- Live ticket monitoring
- Cloud deployment
- Integration with helpdesk software

---

## Author

Likhitha