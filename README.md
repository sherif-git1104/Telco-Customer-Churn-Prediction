# 📊 Telecom Customer Churn Prediction

### An End-to-End Machine Learning Project for Customer Retention Analytics

An end-to-end Machine Learning project that analyzes telecom customer behavior, identifies patterns associated with customer churn, and predicts whether a customer is likely to leave a telecom service.

The project covers the complete Machine Learning workflow, including data preprocessing, exploratory data analysis, feature engineering, feature selection, model comparison, hyperparameter tuning, evaluation, and deployment through an interactive Streamlit application.

The final solution uses a tuned **CatBoost Classifier** to estimate customer churn risk and support data-driven customer retention decisions.

---

## 🎯 Project Objective

Customer churn is a major challenge for subscription-based businesses. Identifying customers who are likely to leave can help organizations prioritize retention activities and improve customer relationships.

The primary objective of this project is to build a Machine Learning model that predicts customer churn using customer demographics, service subscriptions, contract details, and billing information.

### Key Project Goals

- Understand customer churn patterns through Exploratory Data Analysis.
- Identify customer characteristics associated with churn.
- Clean and preprocess raw customer data.
- Create meaningful features from existing customer information.
- Apply feature selection techniques.
- Build and compare multiple Machine Learning algorithms.
- Select and optimize a suitable predictive model.
- Develop an interactive application for customer churn prediction.
- Translate analytical findings into business recommendations.

---

## 📁 Dataset Overview

**Dataset:** Telco Customer Churn

The dataset contains telecom customer information, including demographics, subscribed services, contract types, payment methods, billing details, and churn status.

| Description | Details |
|---|---:|
| Total Records | 7,043 |
| Original Columns | 21 |
| Target Variable | Churn |
| No Churn | 5,174 (73.46%) |
| Churn | 1,869 (26.54%) |
| Training Records | 5,634 |
| Testing Records | 1,409 |

### Target Variable

- **No:** Customer continues using the telecom service.
- **Yes:** Customer has discontinued the telecom service.

---

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Boosting Algorithms | XGBoost, CatBoost |
| Model Evaluation | Classification Metrics, ROC-AUC |
| Model Persistence | CatBoost Model Serialization |
| Application Development | Streamlit |
| Development Environment | Jupyter Notebook, VS Code |
| Version Control | Git, GitHub |

---

## 🔄 Project Workflow

The project follows a structured end-to-end Machine Learning workflow.

1. Data Collection
2. Data Understanding
3. Data Cleaning and Preprocessing
4. Exploratory Data Analysis (EDA)
5. Feature Engineering
6. Feature Encoding
7. Feature Selection
8. Train-Test Split
9. Machine Learning Model Development
10. Model Comparison
11. Hyperparameter Tuning
12. Model Evaluation
13. Model Saving and Verification
14. Streamlit Application Development
15. Application Testing

---

## 🧹 Data Cleaning and Preprocessing

The following preprocessing operations were performed:

- Checked dataset dimensions and data types.
- Identified missing values and duplicate records.
- Converted `TotalCharges` into a numerical data type.
- Identified and handled 11 blank values in `TotalCharges`.
- Removed the `customerID` column because it does not provide useful predictive information.
- Converted categorical variables into numerical representations.
- Prepared the dataset for Machine Learning model development.

---

## 📊 Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand customer behavior and identify patterns associated with churn.

### Important Observations

- Month-to-month contract customers showed a churn rate of approximately **42.71%**.
- One-year contract customers showed a churn rate of approximately **11.27%**.
- Two-year contract customers showed a churn rate of approximately **2.83%**.
- Fiber optic internet customers showed a churn rate of approximately **41.89%**.
- Customers using electronic check payments showed a churn rate of approximately **45.22%**.

### Customer Behavior Analysis

| Feature | Non-Churn Customers | Churn Customers |
|---|---:|---:|
| Average Tenure | 37.57 months | 17.98 months |
| Average Monthly Charges | 61.27 | 74.44 |
| Average Total Charges | 2,549.91 | 1,531.80 |

These observations highlight differences in customer behavior and service usage between churn and non-churn groups.

---

## ⚙️ Feature Engineering

Feature engineering was performed to create additional information that could help Machine Learning models identify customer behavior patterns.

### Engineered Features

- **TenureCategory:** Categorized customers based on their tenure.
- **AverageMonthlySpending:** Explored average spending behavior.
- **AdditionalServiceCount:** Counted the number of additional services subscribed to by each customer.

The final model uses the selected feature set after preprocessing and feature selection.

---

## 🎯 Feature Selection

Multiple feature selection techniques were explored to identify relevant predictors.

### Techniques Used

1. Correlation Analysis
2. Chi-Square Test
3. ANOVA
4. Mutual Information
5. Random Forest Feature Importance
6. Recursive Feature Elimination (RFE)

The original 40-feature encoded dataset was reduced to **20 selected features** for the final model.

### Final Selected Features

1. gender
2. SeniorCitizen
3. Partner
4. Dependents
5. tenure
6. PaperlessBilling
7. MonthlyCharges
8. TotalCharges
9. AdditionalServiceCount
10. MultipleLines_No
11. InternetService_Fiber optic
12. OnlineSecurity_No
13. OnlineBackup_No
14. DeviceProtection_No
15. TechSupport_No
16. StreamingMovies_Yes
17. Contract_Month-to-month
18. Contract_Two year
19. PaymentMethod_Bank transfer (automatic)
20. PaymentMethod_Electronic check

---

## 🤖 Machine Learning Algorithms

Eight classification algorithms were implemented and compared.

### Algorithms Used

1. Logistic Regression
2. Decision Tree
3. Random Forest
4. Support Vector Machine (SVM)
5. K-Nearest Neighbors (KNN)
6. Gradient Boosting
7. XGBoost
8. CatBoost

Models were evaluated using both the original 40-feature encoded dataset and the reduced 20-feature selected dataset.

A total of **16 model configurations** were compared.

### Evaluation Metrics

The following evaluation metrics were considered:

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC Score
- Confusion Matrix

ROC-AUC was also considered to evaluate the model's ability to distinguish between churn and non-churn customers.

---

## 🏆 Final Model: CatBoost Classifier

The tuned CatBoost Classifier was selected as the final model for the application.

### Model Configuration

| Hyperparameter | Value |
|---|---|
| Algorithm | CatBoost Classifier |
| Iterations | 200 |
| Learning Rate | 0.05 |
| Depth | 3 |
| L2 Leaf Regularization | 9 |
| Class Weights | Balanced |
| Random State | 42 |

### Test Set Performance

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 74.38% |
| Precision | 51.09% |
| Recall | 81.28% |
| F1-Score | 62.75% |
| ROC-AUC | 84.62% |

### Confusion Matrix

| | Predicted No | Predicted Yes |
|---|---:|---:|
| Actual No | 744 | 291 |
| Actual Yes | 70 | 304 |

### Model Interpretation

- **Accuracy (74.38%):** The model correctly classified approximately 74.38% of test customers.
- **Precision (51.09%):** Of the customers predicted to churn, approximately 51.09% actually churned.
- **Recall (81.28%):** The model identified approximately 81.28% of actual churn customers.
- **F1-Score (62.75%):** Represents the balance between precision and recall.
- **ROC-AUC (84.62%):** Indicates good ability to distinguish between churn and non-churn customers.

The model emphasizes identifying a high proportion of potential churn customers, which can be useful when designing customer retention strategies.

---

## 🔬 Cross-Validation

Five-fold cross-validation was performed to evaluate model consistency across different data splits.

| Metric | Mean Score | Standard Deviation |
|---|---:|---:|
| Accuracy | 75.03% | 1.42% |
| Precision | 51.92% | 1.82% |
| Recall | 81.07% | 2.57% |
| F1-Score | 63.28% | 1.81% |
| ROC-AUC | 85.10% | 1.22% |

The cross-validation results provide an additional view of model performance and variation across folds.

---

## 🔧 Hyperparameter Tuning

Hyperparameter tuning was performed to identify a suitable CatBoost configuration.

The tuning process explored:

- Number of iterations
- Learning rate
- Tree depth
- L2 leaf regularization
- Class weight configuration

### Best Hyperparameters

```python
CatBoostClassifier(
    auto_class_weights='Balanced',
    depth=3,
    iterations=200,
    l2_leaf_reg=9,
    learning_rate=0.05,
    random_seed=42,
    verbose=0
)
```

The best cross-validation ROC-AUC score obtained during tuning was approximately **0.8508**.

---

## ⚖️ Classification Threshold Analysis

The default classification threshold of 0.5 was used for the reported test-set evaluation.

Threshold analysis was also explored to understand the trade-off between:

- False Positives
- False Negatives
- Precision
- Recall

A lower classification threshold can identify more potential churn customers but may also increase false-positive predictions.

The appropriate threshold depends on the business cost of retention campaigns and missed churn customers.

---

## 🚀 ChurnIQ – Streamlit Application

ChurnIQ is an interactive customer churn prediction application developed using Streamlit.

It allows users to enter customer information and receive a churn prediction along with the estimated churn likelihood.

### Application Preview

**1. ChurnIQ Homepage**

![ChurnIQ Homepage](Screenshots/01_homepage.png)

**2. Customer Profile and Services**

![Customer Profile](Screenshots/02_customer_profile.png)

**3. Churn Prediction Result**

![Churn Prediction Result](Screenshots/03_prediction_result.png)

### Application Features

- Interactive customer information form.
- Customer demographics and service details.
- Contract and billing information.
- Automatic feature engineering.
- Categorical feature encoding.
- Selected feature alignment with the trained model.
- Real-time churn prediction.
- Estimated churn probability.
- Customer risk interpretation.

### Prediction Output

The application provides:

- Predicted churn class.
- Estimated churn likelihood.
- Customer risk interpretation.

The application uses the saved tuned CatBoost model and selected feature configuration.

---

## 📈 Business Insights

The analysis highlights several customer groups that may require additional retention attention.

### Important Customer Groups

- Customers using month-to-month contracts.
- Customers with shorter tenure.
- Customers using fiber optic internet.
- Customers paying through electronic checks.
- Customers with higher monthly charges.

### Potential Business Applications

Telecom companies could use churn predictions to:

- Identify customers who may be at risk of leaving.
- Prioritize customer retention campaigns.
- Develop targeted promotional offers.
- Improve customer engagement.
- Support data-driven retention decisions.

These are potential business applications of the model, not measured outcomes from a deployed business system.

---

## 📂 Project Structure

```text
Telecom-Customer-Churn-Prediction/
│
├── Models/
│   ├── catboost_churn_model.cbm
│   └── selected_features.json
│
├── Screenshots/
│   ├── 01_homepage.png
│   ├── 02_customer_profile.png
│   └── 03_prediction_result.png
│
├── app.py
├── predict_churn.py
├── start_app.bat
├── requirements.txt
├── telco_proj.ipynb
├── Telco-Customer-Churn.csv
├── README.md
└── .gitignore
```

---

## 💻 How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/sherif-git1104/Telco-Customer-Churn-Prediction.git
```

### 2. Navigate to the Project Directory

```bash
cd Telco-Customer-Churn-Prediction
```

### 3. Install Application Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
python -m streamlit run app.py
```

### 5. Open the Application

Open the following address in your browser:

```text
http://localhost:8501
```

Keep the terminal running while using the application.

### Alternative Startup

On Windows, you can also run:

```text
start_app.bat
```

This batch file installs the listed application dependencies and starts the Streamlit application.

---

## 📦 Requirements

The application dependencies are listed in `requirements.txt`.

```text
catboost==1.2.10
streamlit==1.40.2
pandas==2.2.3
numpy==1.26.4
pyarrow==17.0.0
```

Additional libraries may be required to reproduce the complete notebook experimentation workflow, including visualization and model comparison.

---

## ⚠️ Project Limitations

- The dataset represents a particular telecom customer population and may not generalize to every telecom business.
- Model predictions are estimates and should not be treated as guaranteed customer behavior.
- The test set was used during model comparison and threshold exploration. Therefore, the reported test performance should be considered provisional rather than a fully independent final estimate.
- An independent holdout dataset would provide a stronger assessment of generalization.
- The model's precision indicates that some customers predicted to churn may not actually leave.

---

## 🔮 Future Improvements

- Evaluate the model on an independent external dataset.
- Explore additional feature engineering techniques.
- Improve churn prediction precision while maintaining useful recall.
- Add customer-level retention recommendations.
- Deploy the application on a cloud platform.
- Monitor model performance as new customer data becomes available.

---

## 👨‍💻 Author

**MOHAMED SHERIF P A**

- **GitHub:** https://github.com/sherif-git1104
- **LinkedIn:** https://www.linkedin.com/in/mohamed-sheriff-b98980332/

---

⭐ If you find this project useful, consider giving the repository a star!