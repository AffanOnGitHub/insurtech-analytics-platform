"""Simple test data generator for P&C Insurance"""
from faker import Faker
import pandas as pd

fake = Faker()

# Generate 10 sample policies
data = []
for i in range(10):
    data.append({
        'policy_id': f'POL-{i+1000}',
        'customer_name': fake.name(),
        'policy_type': fake.random_element(['Auto', 'Home', 'Commercial']),
        'premium': fake.random_int(500, 5000),
        'start_date': fake.date_this_year()
    })

df = pd.DataFrame(data)
print(df)

# Save to sample folder
df.to_csv('../sample/test_policies.csv', index=False)
print("\n✅ Test data saved to data/sample/test_policies.csv")
