
# Restaurant Recommendation System

This project aims to recommend restaurants based on their types, areas, and popularity using a dataset from Zomato.


## Datasets

The dataset used in this project is sourced from Zomato and contains information about various restaurants, including their names, types, areas, ratings, and number of ratings.
## Data Preprocessing

1. Removed unnecessary columns (Unnamed: 0.1, Unnamed: 0).
2. Filled null values in rate (out of 5) and avg cost (two people) columns with their respective means.
3. Converted cuisines type, restaurant type, and area columns into lists and merged them into a single tags column.
## Recommending Popular Restaurants

1. Filtered restaurants with fewer than 500 ratings.
2. Sorted and selected the top 50 restaurants based on rating and number of ratings.
## Recommendation According to Types and Area

1. Created a new dataframe containing restaurant name and tags.
2. Removed spaces between words in tags column.
3. Applied stemming to tags column.
4. Used CountVectorizer to convert tags into vectors.
5. Calculated cosine similarity between restaurants based on their tags.
6. Implemented a function to recommend similar restaurants based on a given restaurant name.
## Libraries Used

numpy, pandas, pickle, ast, sklearn, nltk
## Files

1. zomato.csv: The original dataset.
2. res_types.pkl: Pickled file containing the processed dataframe for type and area-based recommendations.
3. similarity.pkl: Pickled file containing the cosine similarity matrix.
4. res_popular.pkl: Pickled file containing the top 50 popular restaurants.
5. restaurant.pkl: Pickled file containing the original restaurant dataframe.
## Screenshots

![App Screenshot](UI/image1.png)

## Usage/Examples
Popularity Based Recommendations:
The popularity-based recommender system recommends books based on their popularity among all users.
```python
import pickle

# Load the popularity-based recommender data
res_popular = pickle.load(open('res_popular.pkl', 'rb'))

# Display the top 50 recommended restaurants
print(res_popular.head(50))
```

Content-Based Filtering Recommendations:
The Content-Based Filtering recommender system recommends books based on restaurant types and areas.
```python
import pickle

# Load the collaborative filtering data
restaurant = pickle.load(open('restaurant.pkl', 'rb'))

def recommend_acc_type(restaurant_name):
    # Function to recommend books based on user similarities
    pass

# Example usage
recommend('Olive Bar And Kitchen')
