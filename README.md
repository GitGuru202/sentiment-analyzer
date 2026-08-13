# Sentiment Analyzer

## Project Overview

This project is a **Sentiment Analyzer** that analyzes text and classifies it as:

- Positive
- Negative
- Neutral

The project is designed to demonstrate natural language processing (NLP), text preprocessing, and sentiment classification using Python.

## Features

- Text cleaning and preprocessing
- Sentiment analysis using **VADER**
- Sentiment analysis using **TextBlob**
- Positive, negative, and neutral classification
- Sentiment score calculation
- Interactive Streamlit dashboard
- Real-time/demo sentiment analysis

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- VADER Sentiment
- TextBlob

## Project Structure

```text
sentiment-analyzer/
├── app.py
├── README.md
└── requirements.txt
```

> Update the file names above if your project uses different files.

## Installation

Clone the repository:

```bash
git clone https://github.com/GitGuru202/sentiment-analyzer.git
```

Move into the project folder:

```bash
cd sentiment-analyzer
```

Install the required packages:

```bash
pip install streamlit pandas numpy plotly vaderSentiment textblob
```

## How to Run

Start the Streamlit application:

```bash
python -m streamlit run app.py
```

Then open the local URL shown in the terminal, usually:

```text
http://localhost:8501
```

## How It Works

The application follows this workflow:

```text
Input Text
     ↓
Text Cleaning
     ↓
Sentiment Analysis
     ↓
Sentiment Score
     ↓
Positive / Neutral / Negative
     ↓
Dashboard Visualization
```

## Sentiment Models

### VADER

VADER is a rule-based sentiment analysis tool designed particularly for text such as social media content.

### TextBlob

TextBlob calculates polarity and subjectivity to help determine the sentiment of text.

## Example

Input:

```text
I really love this product! It is amazing.
```

Output:

```text
Sentiment: Positive
```

Input:

```text
The service is terrible and very disappointing.
```

Output:

```text
Sentiment: Negative
```

## Use Cases

This project can be applied to:

- Social media monitoring
- Customer feedback analysis
- Product reviews
- Brand sentiment analysis
- Customer support feedback
- Opinion mining

## Future Improvements

- Add transformer-based models such as BERT
- Connect to live social-media data
- Add multilingual sentiment analysis
- Store historical sentiment results
- Add advanced charts and analytics
- Deploy the application online

## Author

**GitGuru202**

## License

This project is intended for educational and demonstration purposes.
