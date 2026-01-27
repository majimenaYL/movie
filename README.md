# Chinese Movie Crawler, Visualization, Sentiment Analysis, and Recommendation System

This repository implements an end-to-end movie data system that combines web crawling, data visualization, NLP-based sentiment analysis, and personalized recommendation. It collects movie metadata and user reviews from multiple movie websites, performs sentiment analysis on reviews, generates recommendations using both sequence modeling and collaborative filtering, and presents insights through an interactive front-end dashboard.

---

## Abstract

This project builds a movie data crawler + visualization + NLP sentiment analysis recommendation system. It integrates a deep learning LSTM model, a dual machine-learning recommendation strategy, Scrapy-based crawling, PaddleNLP sentiment analysis, and visualization techniques. The system includes a front-end UI and back-end services, covering modules for data crawling, sentiment analysis, recommendation, and visual analytics, supported by a well-structured database design. Testing shows that the system functions reliably, meets performance requirements, and produces recommendations recognized by users. Future work includes optimizing recommendation algorithms, improving sentiment analysis accuracy, and enhancing visualization and interaction.

---

## Keywords

- movie recommendation system  
- LSTM (deep learning)  
- collaborative filtering (user-based / item-based)  
- Scrapy web crawler  
- PaddleNLP sentiment analysis  
- ECharts visualization  

---

## Background and Motivation

With the rapid development of the internet and big data technologies, the volume of data in the film industry has grown dramatically. In modern data-driven film markets, analytics typically involves three types of information:

1. user demographic/background information  
2. objective market indicators and aggregated viewing behaviors  
3. public opinion signals such as subjective perceptions, attitudes, emotions, and behavioral tendencies  

Mining and analyzing these data sources can support better decision-making in content production, marketing, distribution, and audience engagement. This project provides a practical system that collects movie and review data, analyzes sentiment, and generates personalized recommendations, offering users a more comprehensive and tailored movie discovery experience.

---

## Features

- Movie Data Crawling  
  - Collects movie metadata such as title, genre, cast, and synopsis  
  - Crawls review and rating data and stores it in a database  

- Sentiment Analysis  
  - Classifies review sentiment (positive / negative / neutral) using PaddleNLP  
  - Uses sentiment as a signal for popularity analysis and recommendation enhancement  

- Recommendation System  
  - LSTM-based modeling of user behavior sequences to capture temporal preferences  
  - Dual collaborative filtering approach:
    - user-based collaborative filtering  
    - item-based collaborative filtering  

- Visualization Dashboard  
  - Visualizes statistics such as genre distribution, rating distribution, cast frequency, and sentiment breakdown  
  - Supports interactive exploration (filtering, drill-down, linkage) depending on implementation  

---

## Tech Stack

### Crawling and Data Processing
- Scrapy (engine, scheduler, downloader, spiders, pipelines)
- Data cleaning and ETL: Python/SQL (as implemented in this repository)

### Sentiment Analysis
- PaddleNLP for review sentiment inference

### Recommendation
- Deep learning: LSTM sequence modeling (PyTorch implementation)
- Machine learning: collaborative filtering (User-based CF / Item-based CF)

### Front-End and Visualization
- Vue for UI development
- ECharts for interactive charts and analytics

### Back-End and Database
- Database: MySQL (or another relational DB based on your setup)
- Back-end service: aligned with repository implementation
  - If a Java service is included: Spring Boot + MyBatis
  - If a Python service is used: Flask/FastAPI-based endpoints, etc.

---

## System Architecture

The system follows a front-end/back-end separation pattern and consists of three layers:

1. Presentation Layer (Vue + ECharts)
   - authentication (login/register)
   - browsing and navigation
   - search and movie detail pages
   - review display and interactions
   - analytics dashboards

2. Service Layer
   - API services for data querying and recommendation delivery
   - recommendation engine (LSTM + collaborative filtering)
   - sentiment analysis service (PaddleNLP inference)
   - data management and business logic

3. Data Layer (Relational Database)
   - tables for movies, users, reviews/ratings, etc.
   - indexing and transactional operations for performance and consistency

---

## Core Methods

### 1) LSTM for Sequential Preference Modeling

LSTM networks use gating mechanisms (input, forget, output gates) to control information flow and mitigate vanishing gradients in long sequences. In this project, LSTM can be used to model user browsing and rating histories as sequences, learning a temporal representation of user preferences that improves recommendation quality.

### 2) Dual Collaborative Filtering Strategy

- User-based Collaborative Filtering  
  Computes similarity between users and recommends movies liked by similar users.

- Item-based Collaborative Filtering  
  Computes similarity between movies and recommends movies similar to those the user has already liked.

### 3) Sentiment Analysis with PaddleNLP

Review text is analyzed for sentiment polarity. Sentiment scores can be used:
- as a quality/popularity signal in visualization
- as additional features or weights in recommendation ranking

### 4) Visualization with ECharts

Movie statistics and sentiment distribution are displayed via interactive charts. Typical visualizations include:
- genre distribution
- rating histogram
- sentiment breakdown (positive/negative/neutral)
- actor frequency and trend views

---

## Database Design (Typical)

- Movies table: movie_id, title, genre, cast, synopsis, etc.
- Users table: user_id, username, password_hash, created_at, last_login, etc.
- Reviews table: review_id, user_id, movie_id, rating, review_text, sentiment_label, created_at, etc.

Indexes are typically created on frequently queried fields (e.g., title, genre, movie_id, user_id) to improve lookup and filtering performance.

---

## Testing and Evaluation

- Functional Testing
  - verifies crawling correctness and completeness
  - checks sentiment inference stability and output format
  - validates recommendation logic and result sanity
  - verifies visualization rendering and interactive behaviors

- Performance Testing
  - measures response time for search, detail view, and recommendation endpoints
  - evaluates throughput under concurrent access
  - monitors resource usage (CPU/memory) under load

- Recommendation Quality
  - user feedback and click/interaction metrics
  - comparison across algorithms for accuracy and diversity (as implemented)

---

## Future Work

- Recommendation
  - add attention mechanisms to improve sequence modeling
  - integrate multimodal movie features (posters, trailers, audio)
  - explore hybrid recommenders (content-based + CF + deep models)
  - dynamic ensemble weighting across algorithms

- Sentiment Analysis
  - adopt transformer-based sentiment models
  - use domain adaptation and data augmentation
  - incorporate external knowledge (sentiment lexicons, knowledge graphs)
  - model ensembling for robustness

- Visualization
  - improve UI/UX and responsiveness
  - add richer interactions (cross-filtering, drill-down, explanations)
  - real-time dashboards and streaming updates
  - explanation-oriented visualizations for recommendation reasons

---

## License

Specify your license here (e.g., MIT, Apache-2.0) if applicable.
