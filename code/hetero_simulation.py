import numpy as np
import pandas as pd
from scipy.stats import lognorm, poisson

# Set seed for reproducibility
np.random.seed(2601) 


# SIMULATION PARAMETERS
N = 1000
n_farmers = 500
n_shopkeepers = 500
prop_treated = 0.5

# CREATE BASE DATAFRAME

# Create entrepreneur IDs
df = pd.DataFrame({
    'id': np.arange(1, N + 1)
})

# X1: Entrepreneurt types: 1 = Farmer, 0 = Shopkeeper
df['x1'] = np.concatenate([
    np.ones(n_farmers, dtype=int), 
    np.zeros(n_shopkeepers, dtype=int)
])

# Shuffle the dataframe to mix types
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# BASELINE CHARACTERISTICS
# For farmers: more vulnerable (lower mean, higher variance in log scale)
# For shopkeepers: more stable (higher mean, lower variance)

# y0: Baseline income (log-normal)
# Log-means by type entrepreneur types
logmean_farmer = 7.2    # Lower baseline
logmean_shop = 8.0      # Higher baseline

# Log-standard deviations
logstd_farmer = 0.6     # Higher variance  
logstd_shop = 0.4       # Lower variance

# Generate baseline income (pre-treatment)
baseline_income = np.zeros(N)
for i in range(N):
    if df.loc[i, 'x1'] == 1:  # Farmer
        log_income = np.random.normal(logmean_farmer, logstd_farmer)
    else:  # Shopkeeper
        log_income = np.random.normal(logmean_shop, logstd_shop)
    baseline_income[i] = np.exp(log_income)

df['y0'] = np.round(baseline_income, 2)

# BASELINE COVARIATES (for realism)

# X2: Years of experience (Normal, 0-30 years)
# Farmers tend to have more years but shopkeepers might have more relevant experience
# We will add slight correlation with type but keep overlap
experience = np.zeros(N)
for i in range(N):
    if df.loc[i, 'x1'] == 1:  # Farmer
        experience[i] = np.random.normal(15, 8)  # More varied
    else:  # Shopkeeper
        experience[i] = np.random.normal(10, 5)  # More concentrated
experience = np.clip(experience, 0, 30)  # Bound between 0-30 years
df['x2'] = np.round(experience, 1)

# X3: Access to electricity (Binary, Bernoulli)
# Shopkeepers more likely to have electricity
electricity_prob = np.where(df['x1'] == 1, 0.3, 0.8)  # 30% farmers, 80% shopkeepers
df['x3'] = np.random.binomial(1, electricity_prob)

# X4: Female entrepreneur (Binary)
# Equal probability across types
df['x4'] = np.random.binomial(1, 0.4, N)

# X5: Number of dependents (Poisson)
# Farmers tend to have more dependents
dependents_mean = np.where(df['x1'] == 1, 3.5, 2.2)
df['x5'] = poisson.rvs(dependents_mean)

# TREATMENT ASSIGNMENT

# Simple random assignment (lottery)
df['t'] = np.random.binomial(1, prop_treated, N)

# y1: GENERATE OUTCOME (6 months later)

# Initialize outcome
outcome_income = np.zeros(N)

for i in range(N):
    # Base income evolution (control group logic)
    if df.loc[i, 'x1'] == 1:  # Farmer
        # Natural growth: small or stagnant with volatility
        log_growth = np.random.normal(0.02, 0.3)  # Small mean growth, high volatility
    else:  # Shopkeeper  
        # Natural growth: more consistent
        log_growth = np.random.normal(0.05, 0.15)  # Better mean growth, lower volatility
    
    # Start from baseline (in log space for multiplicative effects)
    log_outcome = np.log(df.loc[i, 'y0']) + log_growth
    
    # TREATMENT EFFECTS
    if df.loc[i, 't'] == 1:
        if df.loc[i, 'x1'] == 1:  # Treated Farmer: "BUFFER" effect
            # Primary effect: Reduce downside risk
            # We implement this by reducing the probability of very bad outcomes
            # If natural outcome is very low, treatment provides a floor
            if log_outcome < np.log(df.loc[i, 'y0']) - 0.5:  # Bad shock
                log_outcome = np.log(df.loc[i, 'y0']) - 0.2  # Buffer: less bad
            # Small mean effect: slight positive bump
            log_outcome += np.random.normal(0.03, 0.1)
            
        else:  # Treated Shopkeeper: "BOOST" effect
            # Primary effect: Multiplicative return on investment
            # Consistent positive effect on mean
            investment_return = np.random.normal(0.25, 0.1)  # ~28% return on $100
            log_outcome += investment_return
    
    # Add some irreducible noise (idiosyncratic shocks)
    log_outcome += np.random.normal(0, 0.08)
    
    # Convert back to income
    outcome_income[i] = np.exp(log_outcome)

df['y1'] = np.round(outcome_income, 2)

# Calculate income change for convenience
df['y2'] = df['y1'] - df['y0']
df['y3'] = ((df['y1'] - df['y0']) / 
                    df['y0'] * 100)

# SAVE TO CSV
df.to_csv("heterogeneity_data.csv", index=False)