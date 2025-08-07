import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

# Sample transaction data (replace with your actual data)
data = {
    'TransactionID': [1, 1, 2, 2, 2, 3, 3, 4, 4, 5, 5, 5],
    'ProductID': ['A', 'B', 'A', 'C', 'D', 'B', 'C', 'A', 'D', 'B', 'C', 'E']
}
df = pd.DataFrame(data)

# Create a transaction matrix
transactions = df.groupby('TransactionID')['ProductID'].apply(list).reset_index()
transaction_matrix = pd.get_dummies(transactions['ProductID'].apply(pd.Series).stack()).sum(level=0)

# Apply Apriori algorithm
frequent_itemsets = apriori(transaction_matrix, min_support=0.2, use_colnames=True)

# Generate association rules
rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1.2)

# Sort rules by lift
rules = rules.sort_values('lift', ascending=False)

# Print the top 5 rules
print("Top 5 Association Rules:\n", rules.head())

#Further analysis (optional):  You can add more sophisticated analysis here, such as:
# - Visualizing the rules using network graphs (e.g., NetworkX)
# - Incorporating confidence and support thresholds for filtering
# - Applying more advanced association rule mining algorithms


#Example of adding a visualization (requires matplotlib)
#import matplotlib.pyplot as plt
#plt.figure(figsize=(10,6))
#plt.scatter(rules['support'], rules['confidence'], c=rules['lift'], cmap='viridis')
#plt.colorbar(label='Lift')
#plt.xlabel('Support')
#plt.ylabel('Confidence')
#plt.title('Association Rules')
#plt.show()