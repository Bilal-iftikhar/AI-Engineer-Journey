# Scenario: A bank wants to identify fraudulent transactions.

# There are two possible mistakes:
# 1. False Positive: A genuine transaction is incorrectly marked as fraud.
# 2. False Negative: A fraudulent transaction is incorrectly marked as genuine.
# Which mistake is more dangerous?

tp = 8
tn = 70
fp = 2
fn = 10

precision = tp / (tp + fp)
recall = tp / (tp + fn)

print("Precision: ", precision )
print("Recall", recall)

# Precision 
# 80 % has been promoted from 10 employes like 8 have been promoted and 2 are false positive

#recall (8 / (8 + 10))
# 44.44% has been promoted from 18 employees 
# where it says like 44% are truely promoted which means 8 employees and rest of them were false negative 10 were not promoted
