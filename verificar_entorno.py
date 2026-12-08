"""Comprueba que las librerías principales del proyecto se importan bien."""

import sys

import fastapi
import joblib
import matplotlib
import pandas
import sklearn

print(f"Python       {sys.version.split()[0]}")
print(f"pandas       {pandas.__version__}")
print(f"scikit-learn {sklearn.__version__}")
print(f"matplotlib   {matplotlib.__version__}")
print(f"fastapi      {fastapi.__version__}")
print(f"joblib       {joblib.__version__}")
print("Entorno OK")
