import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Car Dataset Overview", layout="wide")
st.title("Car Dataset Overview")

############ choose the kind of data u want to see ################


st.subheader("Choose Data View")
selected_section = st.radio(
    "Select which dataset to view:",
    ("Raw Data", "Cleaned Data", 'train data'),
    horizontal=True)
    ############# data before anything (raw data)
if selected_section == "Raw Data":
    df = pd.read_csv("data/hatla2ee_data.csv")
    st.write("This is the dataset before cleaning and feature extraction:")
    st.dataframe(df.head(20))
    st.header("Description & Overview") 
    st.info("""
    The dataset for this project was collected from the **Hatla2ee** website, which lists used cars for sale.  
    Initially, the dataset spanned over **800 pages**, with an expected total of more than **34,000 listings**.  
    After the scraping process, the final CSV contained approximately **24,000 entries** due to missing or incomplete data during collection.

    -**Webstie Link::https://eg.hatla2ee.com//en/car/search?make=&city=0&dateMin=0&priceMin=&model=0&body=&dateMax=0&priceMax=**

    **Challenges observed during scraping:**
    - Many missing values (`NaN`) across various columns.
    - Misaligned data entries, with values shifted into incorrect columns.
    - Inconsistent formatting of numerical and categorical columns.
    """)

    st.header("Data Understanding")
    st.info("""
    **Steps performed on the dataset:**
    - Understanding the dataset
    - Discovering the corrupted columns 
    - Changing the datatypes into the right ones
    -discovering the nans 
    - udnerstanding and deciding the target column

    """)

        ############# data after cleaning and feature extraction 
elif selected_section == "Cleaned Data":
    df2 = pd.read_csv("data/car_analysis_clean.csv")
    st.write("This is the dataset after starting to understand it and after cleaning and feature extraction:")
    st.dataframe(df2.head(20))
    st.header("Data Cleaning & Feature Extraction")
    st.info("""
    **Steps performed on the dataset:**
    - cleaned all the columns: 
    - Missing values handled:
    - features extracted ex.(day,month,year,price_kilo,car_age):
    - described numerical columns:
    - described categorical columns:
    - handled the missing data and wrong data location:
    - Then started EDA
    """)
    ################ DATA after feature extraction and pre-prcossissing
else:
    df3 = pd.read_csv("data/X_train.csv")
    st.write("This is the dataset after pre-processing:")
    st.dataframe(df3.head(20))
    st.header("Data preprocessing")
    st.info("""
    **Steps performed on the dataset:**
    - dropped and handled the duplicates
    -handled the target column (price) NANs
    - Capped outliers in numeric columns using IQR metho
    - Dropped irrelevant or redundant columns (e.g., `model_year` after extracting `car_age`)
    - Scaled numeric features with RobustScaler (`kilometers`, `car_age`)
    -  Encoded categorical and numerical features 
    """)





