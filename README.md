\#  Fake News Detection Web Application



A full-stack Machine Learning web application that detects whether a news article is \*Fake\* or \*Real\* using Natural Language Processing.



---



\##  Features

\- User enters news text

\- Machine Learning model predicts \*Fake\* or \*Real\*

\- Fast \& accurate prediction (~99% accuracy)

\- Simple and clean UI

\- REST API using FastAPI



---



\##  Machine Learning Model

\- Algorithm: \*Logistic Regression\*

\- Text Vectorization: \*TF-IDF (Unigrams + Bigrams)\*

\- Accuracy: \*~99%\*

\- Dataset: Kaggle Fake News Dataset



---



\##  Tech Stack



\### Backend

\- Python

\- FastAPI

\- Scikit-learn

\- Pandas

\- Joblib / Pickle



\### Frontend

\- React.js

\- HTML

\- CSS

\- JavaScript



---



\##  Project Structure



fake-news-app/ │ ├── backend/ │   ├── main.py │   ├── train\_model.py │   ├── model/ │   │   ├── model.pkl │   │   └── vectorizer.pkl │ ├── frontend/ │   ├── src/ │   └── public/ │ ├── README.md





API Endpoint



POST /predict



Request Body:



{

&nbsp; "text": "Enter news article text here"

}



Response:



{

&nbsp; "prediction": "Fake News"

}





---

&nbsp;Future Improvements



Improve UI design



Add confidence score



Use deep learning models (LSTM / BERT)



Deploy application online







---

&nbsp;Author



Nireeksha

BCA Student | Machine Learning \& Full Stack Enthusiast





