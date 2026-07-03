import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("House_Price.csv")
import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("House_Price.csv")

# Select features and target
X = df[['sqft_living', 'bedrooms', 'bathrooms']]
y = df['price']

# Train model
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

# Streamlit title
st.title("🏠 House Price Prediction")

st.write("Enter the house details below:")

# User input
sqft = st.number_input("Square Footage", min_value=100)
bedrooms = st.number_input("Bedrooms", min_value=1)
bathrooms = st.number_input("Bathrooms", min_value=1.0)

# Predict button
if st.button("Predict Price"):
    prediction = model.predict([[sqft, bedrooms, bathrooms]])
    st.success(f"Predicted House Price: ${prediction[0]:,.2f}")

