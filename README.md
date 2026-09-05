# Movie Recommender

A machine learning-powered movie recommendation system that suggests movies similar to your selections using content-based filtering.

## Features

- **Smart Recommendations**: Get personalized movie suggestions based on your selected movie using collaborative filtering techniques
- **Rich Movie Database**: Access a comprehensive database of 5,000+ movies with metadata and ratings
- **Visual Interface**: Clean, intuitive Streamlit web interface with movie posters and titles
- **Fast Processing**: Efficient similarity computation for instant recommendations
- **TMDB Integration**: Fetches real movie posters from The Movie Database API

## Getting Started

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Movie-Recommender
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. Prepare the data:
   - Ensure `tmdb_5000_movies.csv` and `tmdb_5000_credits.csv` are in the project directory
   - Run the Jupyter notebook to generate pickle files (or follow the preprocessing steps):
```bash
jupyter notebook movie-recommender.ipynb
```

This will create:
- `movies.pkl`: Processed movies dataset
- `similarity.pkl`: Pre-computed similarity matrix

### Usage

Start the Streamlit application:
```bash
streamlit run app.py
```

The app will open in your browser. To use:
1. Select a movie from the dropdown menu
2. Click the "Recommend" button
3. View 5 recommended movies with posters

## Project Structure

```
.
├── app.py                      # Streamlit web application
├── movie-recommender.ipynb     # Jupyter notebook for data preprocessing and model building
├── requirements.txt            # Python dependencies
├── tmdb_5000_movies.csv       # Movie metadata dataset
├── tmdb_5000_credits.csv      # Credits/cast dataset
├── movies.pkl                  # Processed movies (generated)
├── similarity.pkl              # Similarity matrix (generated)
└── README.md                   # This file
```

## How It Works

1. **Data Processing**: The notebook preprocesses movie data, combining movie information with credits
2. **Feature Engineering**: Creates relevant features for similarity computation
3. **Similarity Calculation**: Uses vectorization and cosine similarity to find movies with similar characteristics
4. **Recommendation Engine**: Recommends the 5 most similar movies to the user's selection

## Technologies Used

- **Streamlit**: Web framework for building the user interface
- **Pandas & NumPy**: Data manipulation and numerical computing
- **Scikit-learn**: Machine learning algorithms and preprocessing
- **Requests**: API calls to fetch movie posters from TMDB
- **Joblib**: Model serialization

## Support & Documentation

For issues or questions:
- Check the [Jupyter notebook](movie-recommender.ipynb) for implementation details
- Review the code comments in [app.py](app.py) for API integration details
- Refer to [Streamlit documentation](https://docs.streamlit.io) for framework questions

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## License

This project is open source and available under the MIT License.