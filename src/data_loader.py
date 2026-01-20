import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

def load_data(filepath):
    """Load dataset from CSV file."""
    # TODO: Implement data loading
    df = pd.read_csv(filepath)
    return df

def preprocess_data(df):
    """Preprocess and clean the dataset."""
    # TODO: Handle missing values
    # TODO: Feature scaling
    # TODO: Encode categorical variables
    pass

def split_data(X, y, test_size=0.2, random_state=42):
    """Split data into train and test sets."""
    return train_test_split(X, y, test_size=test_size, random_state=random_state)
