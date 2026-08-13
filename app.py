import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import time
import re
from datetime import datetime
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from textblob import TextBlob


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Real-Time Sentiment Dashboard",
    page_icon="📊",
    layout="wide"
)


# ============================================================
# SESSION STATE
# ============================================================

if "tweet_data" not in st.session_state:
    st.session_state.tweet_data = pd.DataFrame(
        columns=[
            "Timestamp",
            "Tweet",
            "Clean_Text",
            "Compound",
            "Sentiment"
        ]
    )


# ============================================================
# SENTIMENT ANALYZERS
# ============================================================

vader_analyzer = SentimentIntensityAnalyzer()


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def clean_tweet(text):
    """Clean tweet text by removing URLs, mentions, hashtags and special characters."""

    text = re.sub(
        r"http\S+|www\S+|https\S+",
        "",
        text,
        flags=re.MULTILINE
    )

    text = re.sub(r"@\w+|#\w+", "", text)

    text = re.sub(r"[^\w\s]", "", text)

    return text.strip()


def analyze_sentiment(text, model_choice):
    """Classify text using VADER or TextBlob."""

    clean_text = clean_tweet(text)

    if model_choice == "VADER":

        scores = vader_analyzer.polarity_scores(clean_text)

        compound = scores["compound"]

        if compound >= 0.05:
            sentiment = "Positive"

        elif compound <= -0.05:
            sentiment = "Negative"

        else:
            sentiment = "Neutral"

    elif model_choice == "TextBlob":

        polarity = TextBlob(clean_text).sentiment.polarity

        compound = polarity

        if polarity > 0.05:
            sentiment = "Positive"

        elif polarity < -0.05:
            sentiment = "Negative"

        else:
            sentiment = "Neutral"

    return clean_text, compound, sentiment


def generate_mock_tweet(topic):
    """Generate synthetic tweets for testing the dashboard."""

    sample_templates = [
        (
            "Love the new features in {topic}! Truly game changing! 🚀",
            "Positive"
        ),
        (
            "Extremely disappointed with {topic} performance today. Fix it! 😡",
            "Negative"
        ),
        (
            "Just reading news about {topic}. Let's see what happens next.",
            "Neutral"
        ),
        (
            "{topic} is showing incredible growth this quarter. Super bullish!",
            "Positive"
        ),
        (
            "Horrible customer support regarding {topic}. Never using it again.",
            "Negative"
        ),
        (
            "Interesting updates on {topic}. Worth keeping an eye on.",
            "Neutral"
        ),
        (
            "I really like what {topic} is doing lately!",
            "Positive"
        ),
        (
            "{topic} is not working properly today. Very frustrating.",
            "Negative"
        ),
        (
            "There are some new developments related to {topic}.",
            "Neutral"
        ),
    ]

    template, _ = sample_templates[
        np.random.randint(len(sample_templates))
    ]

    return template.format(topic=topic)


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.title("⚡ Dashboard Controls")

data_source = st.sidebar.radio(
    "Data Source Mode",
    [
        "Mock Real-Time Stream",
        "Live Twitter API (Tweepy)"
    ]
)

topic = st.sidebar.text_input(
    "Tracking Keyword / Hashtag",
    value="AI"
)

model_choice = st.sidebar.selectbox(
    "Sentiment Classification Model",
    [
        "VADER",
        "TextBlob"
    ]
)

update_interval = st.sidebar.slider(
    "Stream Interval (seconds)",
    min_value=1,
    max_value=5,
    value=2
)


# ============================================================
# TWITTER BEARER TOKEN
# ============================================================

bearer_token = ""

if data_source == "Live Twitter API (Tweepy)":

    bearer_token = st.sidebar.text_input(
        "Twitter API Bearer Token",
        type="password"
    )

    st.sidebar.warning(
        "Never share your Bearer Token publicly."
    )


# ============================================================
# BUTTONS
# ============================================================

start_stream = st.sidebar.button(
    "▶️ Start Real-Time Stream"
)

clear_data = st.sidebar.button(
    "🗑️ Clear Live Buffer"
)


# ============================================================
# CLEAR DATA
# ============================================================

if clear_data:

    st.session_state.tweet_data = pd.DataFrame(
        columns=[
            "Timestamp",
            "Tweet",
            "Clean_Text",
            "Compound",
            "Sentiment"
        ]
    )

    st.rerun()


# ============================================================
# MAIN TITLE
# ============================================================

st.title(
    "🛰️ Real-Time Social Media Sentiment Dashboard"
)

st.markdown(
    f"**Live Monitoring Subject:** `{topic}` | "
    f"**Model:** `{model_choice}`"
)


# ============================================================
# METRICS
# ============================================================

col1, col2, col3, col4, col5 = st.columns(5)

metric_total = col1.empty()
metric_pos = col2.empty()
metric_neu = col3.empty()
metric_neg = col4.empty()
metric_score = col5.empty()


st.divider()


# ============================================================
# CHARTS
# ============================================================

chart_col1, chart_col2 = st.columns(2)

with chart_col1:

    st.subheader("📊 Distribution Breakdown")

    pie_chart_placeholder = st.empty()


with chart_col2:

    st.subheader("📈 Sentiment Score Trend")

    line_chart_placeholder = st.empty()


st.divider()


# ============================================================
# LIVE TABLE
# ============================================================

st.subheader("📋 Incoming Live Tweet Stream")

table_placeholder = st.empty()


# ============================================================
# STREAMING ENGINE
# ============================================================

if start_stream:

    st.toast(
        "Streaming engine activated!",
        icon="🚀"
    )

    # --------------------------------------------------------
    # VALIDATE TOPIC
    # --------------------------------------------------------

    if not topic.strip():

        st.error(
            "Please enter a tracking keyword or hashtag."
        )

        st.stop()


    # --------------------------------------------------------
    # INITIALIZE TWEEPY ONLY ONCE
    # --------------------------------------------------------

    client = None

    if data_source == "Live Twitter API (Tweepy)":

        if not bearer_token.strip():

            st.error(
                "Please enter your Twitter/X Bearer Token."
            )

            st.stop()

        try:

            import tweepy

            client = tweepy.Client(
                bearer_token=bearer_token.strip()
            )

        except ImportError:

            st.error(
                "Tweepy is not installed. "
                "Run: pip install tweepy"
            )

            st.stop()

        except Exception as e:

            st.error(
                f"Could not initialize Tweepy: {e}"
            )

            st.stop()


    # --------------------------------------------------------
    # STREAM LOOP
    # --------------------------------------------------------

    for cycle in range(50):

        now = datetime.now().strftime(
            "%H:%M:%S"
        )


        # ====================================================
        # MOCK DATA
        # ====================================================

        if data_source == "Mock Real-Time Stream":

            tweet_text = generate_mock_tweet(topic)


        # ====================================================
        # TWITTER API
        # ====================================================

        else:

            try:

                query = (
                    f"{topic} "
                    f"-is:retweet "
                    f"lang:en"
                )

                tweets = client.search_recent_tweets(
                    query=query,
                    max_results=10
                )

                if tweets.data:

                    tweet_text = np.random.choice(
                        tweets.data
                    ).text

                else:

                    tweet_text = (
                        f"No recent tweets found for "
                        f"{topic}."
                    )


            except Exception as e:

                st.error(
                    f"Tweepy Error: {e}"
                )

                st.info(
                    "Check that your X/Twitter "
                    "Bearer Token is valid and that "
                    "your API access allows this request."
                )

                break


        # ====================================================
        # SENTIMENT ANALYSIS
        # ====================================================

        clean_text, score, label = analyze_sentiment(
            tweet_text,
            model_choice
        )


        # ====================================================
        # ADD DATA
        # ====================================================

        new_row = pd.DataFrame(
            [
                {
                    "Timestamp": now,
                    "Tweet": tweet_text,
                    "Clean_Text": clean_text,
                    "Compound": score,
                    "Sentiment": label
                }
            ]
        )

        st.session_state.tweet_data = pd.concat(
            [
                st.session_state.tweet_data,
                new_row
            ],
            ignore_index=True
        )


        # ====================================================
        # CURRENT DATAFRAME
        # ====================================================

        df = st.session_state.tweet_data


        # ====================================================
        # METRICS
        # ====================================================

        total_tweets = len(df)

        positive_count = (
            df["Sentiment"] == "Positive"
        ).sum()

        neutral_count = (
            df["Sentiment"] == "Neutral"
        ).sum()

        negative_count = (
            df["Sentiment"] == "Negative"
        ).sum()

        average_score = (
            df["Compound"].mean()
            if total_tweets > 0
            else 0
        )


        # ====================================================
        # DISPLAY METRICS
        # ====================================================

        metric_total.metric(
            "Total Analyzed",
            total_tweets
        )

        metric_pos.metric(
            "Positive",
            (
                f"{positive_count} "
                f"({positive_count / total_tweets:.0%})"
            )
            if total_tweets
            else "0"
        )

        metric_neu.metric(
            "Neutral",
            (
                f"{neutral_count} "
                f"({neutral_count / total_tweets:.0%})"
            )
            if total_tweets
            else "0"
        )

        metric_neg.metric(
            "Negative",
            (
                f"{negative_count} "
                f"({negative_count / total_tweets:.0%})"
            )
            if total_tweets
            else "0"
        )

        metric_score.metric(
            "Avg Polarity",
            f"{average_score:.2f}"
        )


        # ====================================================
        # PIE CHART
        # ====================================================

        if total_tweets > 0:

            fig_pie = px.pie(
                df,
                names="Sentiment",
                color="Sentiment",
                color_discrete_map={
                    "Positive": "#22c55e",
                    "Neutral": "#94a3b8",
                    "Negative": "#ef4444"
                },
                hole=0.4
            )

            fig_pie.update_layout(
                margin=dict(
                    t=20,
                    b=20,
                    l=20,
                    r=20
                ),
                height=350
            )

            pie_chart_placeholder.plotly_chart(
                fig_pie,
                use_container_width=True
            )


        # ====================================================
        # LINE CHART
        # ====================================================

        if total_tweets > 0:

            fig_line = px.line(
                df,
                x="Timestamp",
                y="Compound",
                markers=True,
                range_y=[-1.1, 1.1]
            )

            fig_line.add_hline(
                y=0.05,
                line_dash="dash",
                line_color="green",
                annotation_text="Positive Threshold"
            )

            fig_line.add_hline(
                y=-0.05,
                line_dash="dash",
                line_color="red",
                annotation_text="Negative Threshold"
            )

            fig_line.update_layout(
                margin=dict(
                    t=20,
                    b=20,
                    l=20,
                    r=20
                ),
                height=350
            )

            line_chart_placeholder.plotly_chart(
                fig_line,
                use_container_width=True
            )


        # ====================================================
        # LIVE DATA TABLE
        # ====================================================

        table_placeholder.dataframe(
            df[
                [
                    "Timestamp",
                    "Tweet",
                    "Sentiment",
                    "Compound"
                ]
            ]
            .iloc[::-1]
            .head(10),
            use_container_width=True,
            hide_index=True
        )


        # ====================================================
        # WAIT
        # ====================================================

        time.sleep(update_interval)