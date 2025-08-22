import pandas as pd
import numpy as np
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)

data = pd.read_excel("dataset.xlsx", sheet_name='датасет - Клиенты')

# 1 task
res = len(data[(data['IsActiveMember'] == 0) & (data['Balance'] > 100000)])
# print(data[(data['IsActiveMember'] == 0) & (data['Balance'] > 100000)].head(10))
with open('results/1.txt', 'w') as f:
    f.write(str(res))

# 2 task
res = data.groupby(['Geography'])['CreditScore'].mean()
res.to_frame(name='mean').to_csv('results/2.csv')

# 3 task
res = data.groupby(['Card Type'])['Exited'].mean()
res = res.to_frame(name='exit_rate_percent')
res['exit_rate_percent'] = ((1 - res['exit_rate_percent']) * 100)
res.to_csv('results/3.csv')

# 4 task
data['Salary_numeric'] = pd.to_numeric(data['EstimatedSalary'], errors='coerce')

client = data.loc[data['CustomerId'] == 15647311]
geo = client['Geography'].values[0]
salary = client['Salary_numeric'].values[0]

avg_salary_of_country = data.where(data['Geography'] == geo)['Salary_numeric'].mean()
salary_ratio = salary / avg_salary_of_country
with open('results/4.txt', 'w') as f:
    f.write(str(salary_ratio))

# 5 task
data_sorted = data.sort_values(['Geography', 'Salary_numeric'], ascending=[True, False])
top_10 = data_sorted.groupby('Geography').head(10).reset_index(drop=True)
gender_stats = top_10.groupby('Geography').agg(
    women_count=('Gender', lambda x: (x == 'Female').sum()),
    men_count=('Gender', lambda x: (x == 'Male').sum()),
    total_employees=('Gender', 'count')
).reset_index()
result_countries = gender_stats[gender_stats['women_count'] > gender_stats['men_count']]
result_countries.to_csv('results/5.csv')

# 6 task
all_card_types = data['Card Type'].unique()
country_card_types = data.groupby('Geography')['Card Type'].unique()
countries_with_missing_cards = [
    country for country, cards in country_card_types.items()
    if len(cards) < len(all_card_types)
]
with open('results/6.csv', 'w') as f:
    for c in countries_with_missing_cards:
        f.write(f'{c}\n')