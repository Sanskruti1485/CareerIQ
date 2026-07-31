from utils.predictor import predict_role

resume = """
Python
Machine Learning
SQL
Pandas
NumPy
Data Analysis
Power BI
"""

print("Predicted Role:")
print(predict_role(resume))