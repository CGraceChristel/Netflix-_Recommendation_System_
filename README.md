View: https://netflix-recommendationsystem.streamlit.app/
# 🎬 Netflix Movie & TV Show Recommendation System

A content-based recommendation system that suggests movies and TV shows similar to a user's favourite title using **TF-IDF Vectorization and Cosine Similarity**.

The project uses the Netflix Movies and TV Shows dataset to analyze content attributes and generate personalized recommendations through an interactive Streamlit application.

## 📌 Project Overview

Finding movies and TV shows that match personal interests can be challenging when there are thousands of titles available.

This project addresses that problem by developing a content-based filtering system that identifies similarities between titles based on their metadata, including genres, directors, cast, country, and descriptions.

Users can enter a favourite movie or TV show and receive a list of similar recommendations.

## ✨ Features

- **Content-Based Filtering:** Recommends titles based on their content attributes.
- **TF-IDF Vectorization:** Converts textual metadata into numerical feature vectors.
- **Cosine Similarity:** Measures similarity between titles and ranks recommendations.
- **Interactive Streamlit Interface:** Allows users to search for titles and explore recommendations.
- **Exploratory Data Analysis:** Examines content distribution, genres, release years, countries, and ratings.
- **Model Evaluation:** Uses Precision@5 and Precision@10 with genre overlap as a relevance proxy.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Recommendation Algorithm | TF-IDF, Cosine Similarity |
| Web Framework | Streamlit |
| Dataset | Netflix Movies and TV Shows (Kaggle) |

## ⚙️ Recommendation Methodology

The project follows a content-based filtering approach.

### 1. Data Preprocessing
- Handled missing values in relevant text columns.
- Converted and cleaned data fields.
- Normalized textual attributes.
- Combined director, cast, country, genres, and descriptions into a single text feature called `tags`.

### 2. TF-IDF Vectorization

TF-IDF (Term Frequency–Inverse Document Frequency) transforms the combined text features into numerical vectors by assigning importance weights to words.

### 3. Cosine Similarity

Cosine Similarity calculates the similarity between the TF-IDF vectors of different titles. Titles with higher similarity scores are ranked higher in the recommendation results.

### 4. Recommendation Generation

When a user enters a title:
1. The system searches for the title in the dataset.
2. Retrieves its TF-IDF representation.
3. Compares it with other titles using cosine similarity.
4. Sorts similarity scores in descending order.
5. Returns the top 10 recommendations.

## 📊 Model Evaluation

The recommendation system was evaluated using multiple movie and TV show titles.

| Input Title | Precision@5 | Precision@10 |
|---|---:|---:|
| Da 5 Bloods | 0.60 | 0.60 |
| The Trial of the Chicago 7 | 0.80 | 0.50 |
| Breaking Bad | 0.80 | 0.80 |
| Ma Rainey's Black Bottom | 1.00 | 1.00 |
| Dark | 1.00 | 1.00 |

**Evaluation Note:** Precision is calculated using genre overlap as a proxy for recommendation relevance. These results do not represent actual user satisfaction or independently validated recommendation accuracy.

## 📁 Project Structure

```text
Netflix-Recommendation-System/
│
├── app.py
├── recommender.py
├── model_evaluation.py
├── data_preprocessing.py
├── eda.py
├── requirements.txt
├── README.md
│
└── data/
    ├── netflix_titles.csv
    └── processed/
        └── netflix_cleaned.csv
```

## 🚀 Installation and Setup

### Prerequisites
- Python 3.9 or above
- pip
- Git

### 1. Clone the repository

```bash
git clone https://github.com/CGraceChristel/Netflix-_Recommendation_System_.git
```

### 2. Navigate to the project directory

```bash
cd Netflix-_Recommendation_System_
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
[streamlit run app.py](https://netflix-recommendationsystem.streamlit.app/)
```

The application will open in your browser.

## 📂 Dataset

The project uses the **Netflix Movies and TV Shows Dataset** available on Kaggle.

Dataset attributes include:
- Show ID
- Type
- Title
- Director
- Cast
- Country
- Date Added
- Release Year
- Rating
- Duration
- Listed In (Genres)
- Description

The dataset represents an earlier snapshot of Netflix's catalogue and does not contain all currently available titles.

Dataset source: [Netflix Movies and TV Shows – Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows)

## 🔮 Future Enhancements

- Integrate TMDB API to display movie and TV show posters.
- Support recommendations based on multiple favourite titles.
- Improve evaluation using human relevance judgments or user interaction data.
- Explore advanced text representation techniques such as Sentence Transformers.
- Add genre-based filtering and additional recommendation controls.

## 👩‍💻 Author

**Grace Christel**

Computer Science Engineering Student | Aspiring Data Scientist

[GitHub Profile](https://github.com/CGraceChristel)

---

*This project was developed to explore content-based recommendation systems, text vectorization, similarity measurement, and interactive machine learning applications.*
