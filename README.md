## Restaurant Recommendation System

## Introduction

This project is a Content-Based Restaurant Recommendation System that helps users find the best places to eat by solving the problem of too many choices. It uses Machine Learning to analyze restaurant features and reviews to suggest similar options based on what the user likes. The system provides a fast and easy way to get personalized suggestions and see top-rated results.

## Main Objectives

To recommend similar restaurants based on a name provided by the user.

To analyze restaurant cuisines and user reviews using NLP (Natural Language Processing).

To sort all suggestions based on their average ratings so users get the best quality options.

## # How the System Works (Model)----

TF-IDF Vectorization: This converts text reviews into numbers that the computer can understand.

Cosine Similarity: This mathematical formula finds the "distance" between restaurants to see how similar they are based on their features.

Workflow: The user enters a name, the system searches the dataset, finds similar matches, and displays them in a clean table.

## Libraries and Technologies Used

Pandas & NumPy: Used for handling the dataset and performing mathematical operations.

Seaborn & Matplotlib: Used to create charts and graphs for Exploratory Data Analysis (EDA).

Plotly: Used to generate interactive visualizations and plots for deeper data insights.

NLTK (Natural Language Toolkit): Used for Natural Language Processing (NLP) to clean review text and remove "stopwords" (common words like 'the', 'is', etc.).

    Scikit-Learn (Sklearn): The core Machine Learning library used for:

    TfidfVectorizer: To convert restaurant reviews into numerical data.

    Linear Kernel / Cosine Similarity: To calculate how similar two restaurants are based on their features.

## Features & OutputWeb Interface:

    Includes a Home page, a Recommendation page, and a Results page.

    Final Results: The system displays the Name, Cuisines, Rating, and Cost of the top 10 recommended restaurants.

    Benefit: It provides a fast and easy way for users to compare and choose the best place to eat




##  Dataset Information ----

The dataset used for this project contains information about restaurants in Bangalore, including cuisines, ratings, location, and cost.

* **Source:** [Kaggle - Zomato Bangalore Restaurants](https://www.kaggle.com/datasets/himanshupoddar/zomato-bangalore-restaurants)
* **Size:** ~547 MB (Not uploaded to GitHub due to size limits)

**Note:** To run this project locally, download the `zomato.csv` from the link above and place it in the `Dataset/` folder.

---

##  Features
- **Data Preprocessing:** Cleaning and handling missing values in the Zomato dataset.
- **Recommendation Engine:** Suggests similar restaurants based on cuisine and rating.
- **Web Interface:** Interactive UI built with Flask, HTML, and CSS.
- **Model Training:** Jupyter notebook included for model development.

---

##  Project Structure

```text
RestaurantRecommendationSystem/
├── Dataset/
│   └── zomato.csv (Download from Kaggle)
├── Document/
│   └── RRS.docx (Project Documentation)
├── Flask/
│   ├── static/          # CSS, JS, and Images
│   ├── templates/       # HTML files (index.html, web.html)
│   ├── app1.py          # Main Flask Application
│   └── restaurant.pkl   # Saved Model (Optional)
├── Model/
│   └── train_model.ipynb # Machine Learning Notebook
├── .gitignore           # Ignores large files
└── README.md            # Project Overview



Installation & Setup
Clone the Repository:

Bash
git clone [https://github.com/PratikPatil156/Restaurant-Recommendation-System.git](https://github.com/PratikPatil156/Restaurant-Recommendation-System.git)
cd Restaurant-Recommendation-System
Add the Dataset:

Download zomato.csv from Kaggle.

Create a folder named Dataset (if not exists) and move the file there.

Install Dependencies:

Bash
pip install flask pandas numpy scikit-learn
Run the Flask App:

Bash
cd Flask
python app1.py
Open http://127.0.0.1:5000/ in your browser.