import streamlit as st
import pandas as pd 
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px 
import numpy as np
import time 


st.set_page_config(page_title="Exploratory Data Analysis", layout="wide")
st.title("Exploratory Data Analysis (EDA)")


df = pd.read_csv("data/car_analysis_clean.csv")

st.header("Fixed Feature Relationships")
################# progress bar during loading the plots 
progres_bar = st.progress(value=0, text='The model is loading')
for i in range(1, 101):
    progres_bar.progress(i, text=f' loading... {i}%')
    time.sleep(0.0001)
progres_bar.empty()   # empty it to disappear after finish loading 
col1,col2,col3 = st.columns(3)
with col1:

    fig1 = px.histogram(df, x='kilometers', y='price',
                  title='Price vs Kilometers')
    st.plotly_chart(fig1)              

with col3:
    fig2 = px.histogram(df ,x='car_age', y='price', 
    title='Price vs car age')

    st.plotly_chart(fig2)

col4,col5,col6 = st.columns(3)
with col4:

    fig3 = px.histogram(df, x='brand', y='price',
              title='Price vs Brand')
    st.plotly_chart(fig3)
    
with col6:

    fig4 = px.histogram(df, x='transmission', y='price',
              title='Price vs Transmission')
    st.plotly_chart(fig4)

############################  describing the plots 
st.header("Overview")
st.info("""
**Analysis of the 4 Key Plots:**
- Price vs Kilometers and Price vs Car Age are heavily skewed; older cars and cars with higher mileage tend to have lower prices.
- Brand and Transmission type are the main factors affecting the car price
""") 

####################### choices for the user to select the type of analysis,plots and columns
st.header("Interactive Uni-Variate & Bi-Variate Analysis")


analysis_type = st.sidebar.radio("Select Analysis Type:", ["Uni-variate", "Bi-variate"])
if analysis_type == "Uni-variate":
    plot_type = st.sidebar.selectbox("Select Plot Type", ["Histogram","Count","Pie"])
    x_col = st.sidebar.selectbox("Select X Column:", df.columns)

elif analysis_type == "Bi-variate":
    x_col = st.sidebar.selectbox("Select X Column:", df.columns)
    plot_type = st.sidebar.selectbox("Select Plot Type:", 
                                 ["Scatter","Line","Box","Violin","Strip", "Bar", "Count"])

    if plot_type in ["Scatter", "Line", "Box", "Violin", "Strip", "Bar"]:
        y_col = st.sidebar.selectbox("Select Y Column:", df.columns)
    else:
        y_col = None 

submit = st.sidebar.button("Generate Plot")



if submit:
    st.snow()
    if plot_type == "Scatter":
        fig = px.scatter(df, x=x_col, y=y_col, title=f"{y_col} vs {x_col}")
    elif plot_type == "Line":
        fig = px.line(df, x=x_col, y=y_col, title=f"{y_col} vs {x_col}")
    elif plot_type == "Box":
        fig = px.box(df, x=x_col, y=y_col, title=f"{y_col} vs {x_col}")
    elif plot_type == "Violin":
        fig = px.violin(df, x=x_col, y=y_col, title=f"{y_col} vs {x_col}")
    elif plot_type == "Strip":
        fig = px.strip(df, x=x_col, y=y_col, title=f"{y_col} vs {x_col}")
    elif plot_type == "Bar":
        fig = px.bar(df, x=x_col, y=y_col, title=f"{y_col} vs {x_col}")
    elif plot_type == "Count":
        fig = px.histogram(df, x=x_col, title=f"Count Plot of {x_col}")
    elif plot_type == "Histogram":
        fig = px.histogram(df, x=x_col, title=f"Histogram of {x_col}")
    elif plot_type == "Pie":
        fig = px.pie(df, names=x_col, title=f"Pie Chart of {x_col}")

    st.plotly_chart(fig)





