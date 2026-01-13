import joblib
model = joblib.load("best_model.pkl")  # on your local machine
joblib.dump(model, "best_model_compat.pkl", protocol=4)  # save in backward-compatible format
