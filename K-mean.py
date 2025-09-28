import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt


data = {
    'customer' : ['anubhav', 'arun', 'deepak', 'harsh', 'manish', 'prateek'],
    'Age' : [20, 30, 40,22, 38, 25],
    'Spendings' : [100,200,300,110,290,130]

}


df = pd.DataFrame(data)

X = df[['Age', 'Spendings']]

model = KMeans(n_clusters = 2, random_state = 42, n_init = 10)
df['Groups'] = model.fit_predict(X)

plt.figure(figsize = (6,5))
for group in df['Groups'].unique():
    group_data =df[df['Groups'] == group]
    plt.scatter(group_data['Age'], group_data['Spendings'], label = f'Group {group}')

plt.xlabel('Age')
plt.ylabel('Spendings')
plt.title('Customer Segmentation (K-Means Clustering)')
plt.legend()
plt.grid(True)
plt.show()

print(df)
