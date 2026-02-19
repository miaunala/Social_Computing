import pandas as pd
import numpy as np
import statsmodels.api as sm
from statsmodels.stats.diagnostic import acorr_ljungbox

# Read the data
df = pd.read_csv('Sentiment_Data.csv')

# Initialize p and q values
p = 0
q = 0

# Initialize significance thresholds
lb_threshold = 0.05


# Loop until Ljung-Box and Jarque-Bera tests are not significant
while True:
    # ARIMA
    arima_results = sm.tsa.arima.ARIMA(df['Y'], exog=df[['T', 'D', 'P']], order=(p, 0, q)).fit()
    print(arima_results.summary())

    # Check Ljung-Box and Jarque-Bera tests
    lb_p_value = acorr_ljungbox(arima_results.resid, lags=[1])[1][0]



    if lb_p_value > lb_threshold :
        print("Optimal ARIMA order: ({}, 0, {})".format(p, q))
        break

    # Increment p and q values
    p += 1
    q += 1



