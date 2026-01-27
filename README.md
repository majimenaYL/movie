# Chinese Movie Crawler, Visualization, Sentiment Analysis, and Recommendation System

This repository implements an end-to-end movie data system that combines web crawling, data visualization, NLP-based sentiment analysis, AI-powered question answering, and personalized recommendation. It collects movie metadata and user reviews from multiple movie websites, performs sentiment analysis on reviews, generates recommendations using collaborative filtering, and provides intelligent natural language interaction via a large language model API.

---

## Abstract

This project builds a movie data crawler, visualization, sentiment analysis, and recommendation system enhanced with AI question answering capabilities. It integrates Scrapy-based crawling, PaddleNLP sentiment analysis, collaborative filtering recommendation algorithms, Gemini 3 Pro large language model APIs, and interactive visualization techniques.  

The system includes a front-end interface and back-end services, covering modules for data crawling, sentiment analysis, recommendation, AI-powered question answering, and visual analytics, supported by a well-structured database design. Experimental evaluation shows that the system functions reliably, meets performance requirements, and delivers effective recommendations and natural language responses. Future work includes improving recommendation strategies, enhancing sentiment analysis accuracy, and expanding AI-driven reasoning and visualization capabilities.

---

## Keywords

- movie recommendation system  
- AI question answering  
- collaborative filtering (user-based / item-based)  
- Scrapy web crawler  
- PaddleNLP sentiment analysis  
- Gemini 3 Pro API  
- ECharts visualization  

---

## Background and Motivation

With the rapid development of the internet and big data technologies, the volume of data in the film industry has grown dramatically. Modern movie platforms increasingly rely on data-driven techniques to analyze user behavior, public opinion, and market trends.

In addition to traditional data analytics, recent advances in large language models enable more natural and flexible interaction with data systems. By integrating AI-based question answering, users can explore movie information, reviews, and recommendations through natural language queries, significantly improving usability and interpretability.

This project provides a practical system that combines movie data crawling, sentiment analysis, recommendation, visualization, and AI-driven interaction, offering users a richer and more intuitive movie discovery experience.

---

## Features

- Movie Data Crawling  
  - Collects movie metadata such as title, genre, cast, and synopsis  
  - Crawls review and rating data and stores it in a database  

- Sentiment Analysis  
  - Classifies review sentiment (positive / negative / neutral) using PaddleNLP  
  - Uses sentiment signals for popularity analysis and recommendation enhancement  

- Recommendation System  
  - Dual collaborative filtering approach:
    - user-based collaborative filtering  
    - item-based collaborative filtering  
  - Recommendation results can be refined and explained through AI-generated responses  

- AI Question Answering  
  - Integrates the Gemini 3 Pro API to support natural language queries  
  - Allows users to ask questions about movies, reviews, sentiment trends, and recommendations  
  - Provides contextual, data-aware responses grounded in the system’s database  

- Visualization Dashboard  
  - Visualizes genre distribution, rating distribution, cast frequency, and sentiment breakdown  
  - Supports interactive exploration (filtering, drill-down, linkage) depending on implementation  

---

## Tech Stack

### Crawling and Data Processing
- Scrapy (engine, scheduler, downloader, spiders, pipelines)
- Data cleaning and ETL: Python / SQL

### Sentiment Analysis
- PaddleNLP for review sentiment inference

### Recommendation
- Machine learning: collaborative filtering (User-based CF / Item-based CF)

### AI Interaction
- Gemini 3 Pro API for large language model–based question answering
- Natural language interface for querying movie data and recommendation results

### Front-End and Visualization
- Vue for UI development
- ECharts for interactive charts and analytics

### Back-End and Database
- Database: MySQL (or another relational database)
- Back-end services: implemented according to repository setup
  - Flask / FastAPI (Python) or Spring Boot (Java), as applicable

---

## System Architecture

The system follows a front-end/back-end separation pattern and consists of three layers:

1. Presentation Layer (Vue + ECharts)
   - authentication (login/register)
   - browsing and navigation
   - search and movie detail pages
   - AI-based question answering interface
   - analytics dashboards

2. Service Layer
   - API services for data querying and recommendation delivery
   - recommendation engine (collaborative filtering)
   - sentiment analysis service (PaddleNLP inference)
   - AI question answering service (Gemini 3 Pro API)
   - business logic and data orchestration

3. Data Layer (Relational Database)
   - tables for movies, users, reviews/ratings, etc.
   - indexing and transactional operations for performance and consistency

---

## Core Methods

### 1) Collaborative Filtering for Recommendation

- User-based Collaborative Filtering  
  Computes similarity between users and recommends movies liked by similar users.

- Item-based Collaborative Filtering  
  Computes similarity between movies and recommends items similar to those the user has already liked.

### 2) Sentiment Analysis with PaddleNLP

User reviews are analyzed for sentiment polarity. Sentiment scores are used:
- as indicators of movie popularity and public opinion
- as auxiliary signals for recommendation ranking
- as contextual information for AI-generated explanations

### 3) AI Question Answering with Gemini 3 Pro

The system integrates the Gemini 3 Pro API to enable natural language interaction.  
This module allows users to:
- ask questions about specific movies or genres
- query aggregated sentiment trends
- request explanations for recommendation results
- explore the dataset conversationally  

Responses are generated by combining database retrieval with large language model reasoning.

### 4) Visualization with ECharts

Movie statistics and sentiment analysis results are presented via interactive charts, including:
- genre distribution
- rating histograms
- sentiment breakdown (positive / negative / neutral)
- actor frequency and trend analysis

---

## Database Design (Typical)

- Movies table: movie_id, title, genre, cast, synopsis, etc.
- Users table: user_id, username, password_hash, created_at, last_login, etc.
- Reviews table: review_id, user_id, movie_id, rating, review_text, sentiment_label, created_at, etc.

Indexes are created on frequently queried fields to improve search and filtering performance.

---

## Testing and Evaluation

- Functional Testing
  - verifies crawling correctness and data completeness
  - checks sentiment inference stability
  - validates recommendation logic
  - tests AI question answering relevance and consistency
  - verifies visualization rendering and interactions

- Performance Testing
  - measures response time for search, recommendation, and AI queries
  - evaluates throughput under concurrent access
  - monitors CPU and memory usage

- Recommendation and QA Quality
  - user feedback on recommendation relevance
  - qualitative evaluation of AI-generated answers
  - comparison of recommendation diversity and accuracy

---

## Future Work

- Recommendation
  - integrate hybrid recommenders (content-based + CF)
  - incorporate knowledge graphs and richer movie metadata
  - improve explainability of recommendation results

- Sentiment Analysis
  - adopt transformer-based sentiment models
  - domain adaptation and data augmentation
  - multilingual sentiment analysis

- AI Interaction
  - deeper integration of structured data with LLM reasoning
  - multi-turn conversational recommendation
  - controllable and explainable AI responses

- Visualization
  - improved UI/UX and responsiveness
  - richer interaction and real-time updates
  - explanation-oriented visual analytics

---
## Running Instructions

Environment: Python 3.7+, MySQL 8.0, Node.js, npm. Recommended tools: PyCharm and Navicat.

Install MySQL 8.0, create a database named `flask_douban_comment`, and import `flask_douban_comment.sql` using Navicat.  
Default MySQL configuration: host `localhost`, port `3306`, username `root`, password `123456`.  
If your configuration is different, update the backend database settings accordingly.

Open the entire project folder in PyCharm, configure the local Python interpreter (virtual environment recommended), then run the following commands:

```bash
# backend
python -m pip install --upgrade pip
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
pip uninstall pyOpenSSL
pip install pyOpenSSL
python app.py

# frontend
cd vue
npm install
npm run serve


## License

Specify your license here (e.g., MIT, Apache-2.0).
