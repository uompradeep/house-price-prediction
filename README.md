# House Price Prediction Application
https://house-price-prediction.victoriousdesert-e9036454.southindia.azurecontainerapps.io/

## The Problem (OK)

Housing prices are a highly sensitive topic in Singapore. As one of the most expensive countries in the world, Singapore’s housing prices are influenced by many different factors. The objective of this project is to develop a Machine Learning (ML)-based AI model that considers these factors and predicts house prices. The model can provide estimated housing prices based on characteristics such as house size, number of bedrooms, age, location, and other relevant factors. This solution can assist customers who are planning to purchase new HDB units by providing an estimated property price

## Use Case (OK)

The use case here to be addressed with this application is, predicting house prices with the already existing data.

## Solution Overview (OK)

This ML application uses the "Random Forest Regressor algorithm" to generate accurate house price predictions based on the provided input features. The machine learning model is trained using the dataset included in this repository. The `train_model.py` script performs model training and generates the trained model used by the application. The `app.py` script empower the WEB interface.

The solution is containerized. And - deployed to the Azure Cloud.

The features of the application include,
- Machine learning-based house price prediction
- Web interface for entering property information
- Python-based backend
- Docker containerization
- Azure Container Registry (ACR) for storing Docker images
- Deployment using Microsoft Azure

## Datast (OK)

The model use sample dataset HDB (Housing Development Authority), Singapore.

## AI/ML Approach (OK)

This is machine learning-based application & it use "Random Forest Regressor algorithm" to generate accurate house price predictions based on the provided input features. 80% out of the dataset was used for training the model. And - 20% was used for testing it. The features, identified from the dataset are,
   - house_size_sqft (Size of the house in square feet)
   - bedrooms (Number of bedrooms)
   - bathrooms (Number of bathrooms)
   - house_age_years (Number of years since the house was built)
   - distance_city_km (Distance from the house to the nearest city, in kilometers)
   - has_garage (Availability of a garage/car porch)

## Application Architecture (OK)

    house-price-prediction/
    ├── app.py
    ├── train_model.py
    ├── requirements.txt
    ├── house_price_dataset_1000.csv
    ├── Dockerfile
    └── README.md

## Technology Stack (OK)

The application follows cloud-based machine learning architecture using 
  - Python 
  - Streamlit 
  - GitHub
  - Docker 
  - Microsoft Azure
  - Azure Container Registry (ACR)

## Local Setup Instructions & Running the Application (OK)

Clone the repository:

    git clone <your-github-repository-url>

Install the required Python packages:

    pip install -r requirements.txt

Run the application locally:

    python app.py

## Cloud Deployment Details (OK)

Build the Docker image:

    docker build -t house-price-prediction .

Run the container:

    docker run -p 5000:5000 house-price-prediction

The Docker image is stored in Azure Container Registry (ACR) and deployed
to Microsoft Azure.

## URL can be accessed through :
https://house-price-prediction.victoriousdesert-e9036454.southindia.azurecontainerapps.io/

## Author (OK)

Siriwardana Gedara Pradeep Indika Siriwardana (249331C)