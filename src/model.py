from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

def train_model(df):
    X = df[["ma5", "ma20", "vol20"]]
    y = df["return"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, shuffle=False)

    model = LinearRegression()
    model.fit(X_train, y_train)

    df["predicted_return"] = model.predict(X)
    return df, model
