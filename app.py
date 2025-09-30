from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import pandas as pd

restaurant = pickle.load(open('restaurant.pkl', 'rb'))
res_popular = pickle.load(open('res_popular.pkl', 'rb'))
res_types = pickle.load(open('res_types.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html',
                           restaurant_name = list(res_popular['restaurant name'].values),
                           restaurant_type=list(res_popular['restaurant type'].values),
                           area=list(res_popular['area'].values),
                           votes=list(res_popular['num of ratings'].values),
                           rating=list(res_popular['rate (out of 5)'].values)
                           )

@app.route('/recommend')
def recommend_ui():
    return render_template('recommend.html')

@app.route('/recommend_res', methods=['POST'])
def recommend():
    restaurant_name = request.form['restaurant']
    res_index = res_types[res_types['restaurant name'].str.strip() == restaurant_name.strip()].index[0]
    distances = similarity[res_index]
    res_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    recommended_restaurants = []
    for i in res_list:
        restaurant_name = res_types.iloc[i[0]]['restaurant name']
        if restaurant_name in restaurant['restaurant name'].values:
            restaurant_info = restaurant.loc[restaurant['restaurant name'] == restaurant_name].iloc[0]
            recommended_restaurants.append({
                'name': restaurant_name,
                'type': restaurant_info.get('restaurant type', ''),
                'area': restaurant_info.get('area', ''),
                'rating': restaurant_info.get('rate (out of 5)', '')
            })
    return render_template('recommend.html', recommended_restaurants=recommended_restaurants)

if __name__ == '__main__':
    app.run(debug = True)