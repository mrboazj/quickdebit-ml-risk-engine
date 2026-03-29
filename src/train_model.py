from sklearn.ensemble import RandomForestClassifier
import joblib

def train(X, y):
    model = RandomForestClassifier()
    model.fit(X, y)
    return model
