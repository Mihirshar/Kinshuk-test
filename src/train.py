import sys
from data_loader import load_data, preprocess_data, split_data
from model import WeightClassifier
import joblib

def main():
    """Main training pipeline."""
    # TODO: Load data
    print("Loading data...")
    # df = load_data('data/weight_data.csv')
    
    # TODO: Preprocess
    print("Preprocessing data...")
    # X, y = preprocess_data(df)
    
    # TODO: Split data
    # X_train, X_test, y_train, y_test = split_data(X, y)
    
    # TODO: Train model
    print("Training model...")
    # classifier = WeightClassifier(model_type='logistic')
    # classifier.train(X_train, y_train)
    
    # TODO: Evaluate
    # classifier.evaluate(X_test, y_test)
    
    # TODO: Save model
    # joblib.dump(classifier, 'models/weight_classifier.pkl')
    print("Training complete!")

if __name__ == "__main__":
    main()
