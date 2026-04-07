import streamlit as st
import pandas as pd
import numpy as np

st.title("My First Dashboard")


import plotly.figure_factory as ff
import streamlit as st
from numpy.random import default_rng as rng

hist_data = [
    rng(0).standard_normal(200) - 2,
    rng(1).standard_normal(200),
    rng(2).standard_normal(200) + 2,
]
group_labels = ["Group 1", "Group 2", "Group 3"]

fig = ff.create_distplot(
    hist_data, group_labels, bin_size=[0.1, 0.25, 0.5]
)

st.plotly_chart(fig)

# matplotlib chart
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot([1, 2, 3, 4])
st.pyplot(fig)

df = pd.read_csv('data\penguins_size.csv')
st.dataframe(df)

#choose only one value from the speciec
species = st.selectbox('Choose a species', df['species'].unique())

df2 = df.loc[df['species'] == species]
st.dataframe(df2)

#choose multiple values from the speciec
species = st.multiselect('Choose a species', df['species'].unique())

df2 = df.loc[df['species'].isin(species)]
st.dataframe(df2)

#plot
st.line_chart(df2['culmen_length_mm'])

st.dataframe(df2)

st.table(df.head(10))
# st.balloons()

# st.checkbox('yes')
# st.button('Click')

# gender = st.radio('Pick your gender',['Male','Female'])
# if gender == 'Male':
#     st.write('You are Male')
#     print(gender)
# else:
#     st.write('You are Female')
#     print(gender)

# print(gender)

# st.selectbox('Pick your gender',['Male','Female'])
# st.multiselect('choose a planet',['Jupiter', 'Mars', 'neptune'])
# st.select_slider('Pick a mark', ['Bad', 'Good', 'Excellent'])
# st.slider('Pick a number', 0,50)

# st.number_input('Pick a number', 0,10)
# st.text_input('Email address')
# st.date_input('Travelling date')
# st.time_input('School time')
# st.text_area('Description')
# st.file_uploader('Upload a photo')
# st.color_picker('Choose your favorite color')