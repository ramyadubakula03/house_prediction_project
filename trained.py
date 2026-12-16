
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsRegressor
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.metrics import r2_score
import pandas as pd
import joblib

# Load dataset
House = pd.read_csv(
    r"C:\Users\panda\Downloads\house_price_regression_large.csv"
)

# Separate features and target
X = House.drop(columns=['house_price_lakhs'])
y = House['house_price_lakhs']

# Identify columns
cat_cols = X.select_dtypes(
    include=['object', 'category']
).columns.tolist()

num_cols = X.select_dtypes(
    include=['int64', 'float64']
).columns.tolist()

# Numerical preprocessing
num_pipeline = Pipeline([
    ('imputer', SimpleImputer(strategy='median')),
    ('scaler', StandardScaler())
])

# Categorical preprocessing
cat_pipeline = Pipeline([
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('encoder', OneHotEncoder(handle_unknown='ignore'))
])

# Combine preprocessing
preprocessor = ColumnTransformer([
    ('num', num_pipeline, num_cols),
    ('cat', cat_pipeline, cat_cols)
])

# Split data
xtrain, xtest, ytrain, ytest = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Complete pipeline
model = Pipeline([
    ('preprocessor', preprocessor),
    ('regressor', LinearRegression())
])

model2 = Pipeline([
    ('preprocessor', preprocessor),
    ('regressor', KNeighborsRegressor())
])

# Train
model.fit(xtrain, ytrain)

model2.fit(xtrain,ytrain)
# Predict
ypred = model.predict(xtest)

ypred2= model2.predict(xtest)

# Evaluate
print("R2 Score:", r2_score(ytest, ypred))
print("R2 Score for second Model:", r2_score(ytest, ypred2))

# Save model
model_bundle = {
    'model': model
}

joblib.dump(model_bundle, 'house_price_model.joblib')


print("Model successfully Build!")
