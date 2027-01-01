# Model registry

No forecasting model is active. Do not publish forecasts until a model card records target, point-in-time features, data lineage, train/validation/test date windows, leakage checks, baseline comparison, calibration, uncertainty, and failure modes. Use chronological walk-forward evaluation; never random-split time series. Track model/version, training cutoff, feature schema and evaluation artifacts. XGBoost/LightGBM/scikit-learn are candidate tools, not evidence of predictive value.
