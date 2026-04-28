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
