import pandas as pd
from xgboost import XGBRegressor, plot_importance
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import matplotlib.pyplot as plt
import joblib
from pathlib import Path

# ── Resolve paths relative to this script's location ──────────────────────────
BASE_DIR    = Path(__file__).resolve().parent.parent   # project root
DATA_DIR    = BASE_DIR / "data"
MODEL_DIR   = BASE_DIR / "model"
OUTPUT_DIR  = BASE_DIR / "outputs"

# Create directories if they don't exist
MODEL_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

# ── Step 1: Load dataset ───────────────────────────────────────────────────────
df = pd.read_excel(DATA_DIR / "ML_Training_Dataset.xlsx")

# ── Step 2: Select features and target ────────────────────────────────────────
X = df[['Area_m2', 'SlopeScore', 'GHI_Annual']]
y = df['Annual_Energy_kWh']

# ── Step 3: Split dataset (80% train, 20% test) ────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ── Step 4: Train model ────────────────────────────────────────────────────────
model = XGBRegressor(n_estimators=100, learning_rate=0.1, max_depth=4, random_state=42)
model.fit(X_train, y_train)

# ── Step 5: Evaluate ───────────────────────────────────────────────────────────
y_pred = model.predict(X_test)
print("✅ Model Trained Successfully!")
print("📊 MAE:     ", round(mean_absolute_error(y_test, y_pred), 2), "kWh")
print("📈 R² Score:", round(r2_score(y_test, y_pred), 4))

# ── Step 6: Save trained model ─────────────────────────────────────────────────
model_path = MODEL_DIR / "trained_rooftop_model.pkl"
joblib.dump(model, model_path)
print(f"💾 Model saved  →  {model_path}")

# ── Step 7: Plot and save feature importance ───────────────────────────────────
fig, ax = plt.subplots(figsize=(8, 5))
plot_importance(model, ax=ax)
ax.set_title("Feature Importance")
plt.tight_layout()
importance_path = OUTPUT_DIR / "feature_importance.png"
plt.savefig(importance_path)
plt.show()
print(f"📊 Feature importance chart saved  →  {importance_path}")

# ── Step 8: Predict full dataset and export ────────────────────────────────────
df['Predicted_Energy_kWh'] = model.predict(X)
predictions_path = DATA_DIR / "Predicted_Energy_Output.xlsx"
df.to_excel(predictions_path, index=False)
print(f"📁 Predictions saved  →  {predictions_path}")