# 📊 Telecom Customer Churn Prediction

### End-to-End Machine Learning Project for Customer Retention Analytics

An end-to-end Machine Learning project that analyzes telecom customer behaviour and predicts whether a customer is likely to leave the service.

The project focuses on identifying important churn patterns, comparing multiple Machine Learning algorithms, selecting the best-performing model, and generating insights that can help businesses improve customer retention.

---

## 🎯 Project Objective

The main objective is to develop a Machine Learning model that predicts customer churn using customer demographics, subscription details, service usage, contract information, and billing behaviour.

This project aims to:

- Understand customer churn patterns.
- Identify important factors influencing churn.
- Perform data cleaning and feature engineering.
- Build and compare multiple Machine Learning models.
- Select the most suitable predictive model.
- Provide actionable business recommendations.

---

## 📁 Dataset Overview

**Dataset:** Telco Customer Churn

| Description | Details |
|---|---:|
| Total Records | 7,043 |
| Original Columns | 21 |
| Target Variable | Churn |
| No Churn | 5,174 (73.46%) |
| Churn | 1,869 (26.54%) |
| Training Records | 5,634 |
| Testing Records | 1,409 |

The dataset contains customer information such as:

- Customer demographics
- Internet and phone services
- Contract information
- Payment methods
- Monthly and total charges
- Customer tenure
- Churn status

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming |
| Pandas | Data manipulation |
| NumPy | Numerical computation |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| XGBoost | Gradient boosting |
| CatBoost | Machine Learning model |
| Jupyter Notebook | Development environment |
| VS Code | Code editing |
| Git & GitHub | Version control |

---

## 🔄 Project Workflow

The following flowchart represents the complete workflow of the Telco Customer Churn Prediction project.

```text
                 Customer Dataset
                       │
                       ▼
              ┌─────────────────┐
              │ Data            │
              │ Understanding   │
              └────────┬────────┘
                       │
                       ▼
              ┌─────────────────┐
              │ Data Cleaning & │
              │ Preprocessing   │
              └────────┬────────┘
                       │
                       ▼
              ┌─────────────────┐
              │ Exploratory     │
              │ Data Analysis   │
              └────────┬────────┘
                       │
                       ▼
              ┌─────────────────┐
              │ Feature         │
              │ Engineering     │
              └────────┬────────┘
                       │
                       ▼
              ┌─────────────────┐
              │ Categorical     │
              │ Encoding        │
              └────────┬────────┘
                       │
                       ▼
              ┌─────────────────┐
              │ Train-Test Split│
              │ Feature Selection│
              └────────┬────────┘
                       │
                       ▼
              ┌─────────────────┐
              │ Machine Learning│
              │     Models      │
              └────────┬────────┘
                       │
          ┌────────────┼────────────┐
          ▼            ▼            ▼
     Logistic       Decision      Random
    Regression       Tree         Forest
          │            │            │
          ├────────────┼────────────┤
          ▼            ▼            ▼
         SVM           KNN      Gradient Boosting
          │            │            │
          ├────────────┼────────────┤
          ▼            ▼            ▼
       XGBoost       CatBoost
          │            │
          └──────┬─────┘
                 │
                 ▼
          ┌───────────────┐
          │ Model         │
          │ Evaluation    │
          └───────┬───────┘
                  │
                  ▼
          ┌───────────────┐
          │ Cross         │
          │ Validation    │
          └───────┬───────┘
                  │
                  ▼
          ┌───────────────┐
          │ Hyperparameter│
          │ Tuning        │
          └───────┬───────┘
                  │
                  ▼
          ┌───────────────┐
          │ Threshold     │
          │ Analysis      │
          └───────┬───────┘
                  │
                  ▼
          ┌───────────────┐
          │ Final CatBoost│
          │ Model         │
          └───────┬───────┘
                  │
                  ▼
          ┌───────────────┐
          │ Model Saving  │
          │ & Testing     │
          └───────┬───────┘
                  │
                  ▼
          ┌───────────────┐
          │ Churn         │
          │ Prediction    │
          └───────────────┘
```

---

## 🧹 Data Cleaning & Preprocessing

The following preprocessing activities were performed:

- Checked dataset shape and data types.
- Examined missing values.
- Converted `TotalCharges` into numeric format.
- Handled 11 blank `TotalCharges` values by replacing them with 0.
- Removed the `customerID` column because it does not provide useful predictive information.
- Encoded categorical variables.
- Prepared the dataset for Machine Learning.

---

## 📊 Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand customer behaviour and identify factors associated with churn.

### Key Observations

1. Customers with month-to-month contracts showed higher churn.
2. Customers with shorter tenure were more likely to churn.
3. Fiber optic internet customers showed higher churn.
4. Electronic check users showed higher churn.
5. Customers without online security and technical support services showed higher churn.

These observations helped identify customer segments that may require additional retention efforts.

---

## ⚙️ Feature Engineering

Created additional features to improve the model's ability to understand customer behaviour.

| Feature | Description |
|---|---|
| TenureCategory | Categorizes customers based on tenure |
| AverageMonthlySpending | Represents average monthly spending |
| AdditionalServiceCount | Counts additional services used by customers |

### Tenure Categories

- New
- Medium
- Long

---

## 🎯 Feature Selection

Multiple feature selection techniques were explored to identify relevant variables.

Techniques used:

- Correlation Analysis
- Chi-Square Test
- ANOVA
- Mutual Information
- Random Forest Feature Importance
- Recursive Feature Elimination (RFE)

### Feature Selection Results

| Description | Count |
|---|---:|
| Encoded Features | 40 |
| RFE Selected Features | 20 |

The selected features were used to build and evaluate the reduced-feature models.

---

## 🤖 Machine Learning Models

Eight Machine Learning algorithms were implemented and compared.

1. Logistic Regression
2. Decision Tree
3. Random Forest
4. Support Vector Machine (SVM)
5. K-Nearest Neighbors (KNN)
6. Gradient Boosting
7. XGBoost
8. CatBoost

A total of 16 model configurations were evaluated using the original and selected feature sets.

Class weighting was also applied to CatBoost to address the imbalance between churn and non-churn customers.

---

## 🏆 Final Model: CatBoost Classifier

After comparing the models, CatBoost with selected features was chosen as the final model.

### Final Model Performance

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 74.38% |
| Precision | 51.09% |
| Recall | 81.28% |
| F1 Score | 62.75% |
| ROC-AUC | 84.62% |

### Confusion Matrix

```text
[[744 291]
 [ 70 304]]
```

### Interpretation

- **True Negatives:** 744
- **False Positives:** 291
- **False Negatives:** 70
- **True Positives:** 304

The model achieved 81.28% recall, meaning it identified a large proportion of actual churn customers.

This is particularly useful in customer retention because missing a customer who is likely to leave can result in lost business.

However, the model also produces false positives, meaning some customers predicted to churn may actually stay.

---

## 🔬 Cross-Validation

Five-fold cross-validation was performed to evaluate model consistency across different data splits.

| Metric | Mean Score | Standard Deviation |
|---|---:|---:|
| Accuracy | 75.03% | 0.0142 |
| Precision | 51.92% | 0.0182 |
| Recall | 81.07% | 0.0257 |
| F1 Score | 63.28% | 0.0181 |
| ROC-AUC | 85.10% | 0.0122 |

The cross-validation results indicate reasonably consistent performance across the five folds.

---

## ⚡ Hyperparameter Tuning

Hyperparameter tuning was performed to improve CatBoost performance.

### Final Parameters

```python
{
    'learning_rate': 0.05,
    'l2_leaf_reg': 9,
    'iterations': 200,
    'depth': 3
}
```

These parameters were selected for the final CatBoost configuration.

---

## 🎚️ Threshold Analysis

Threshold analysis was performed to understand how changing the classification threshold affects churn prediction.

Key observations:

- Lowering the threshold increases recall.
- Higher recall helps identify more potential churn customers.
- Lower thresholds can also increase false positives.
- The default threshold of 0.5 was used for the reported baseline metrics.

The appropriate threshold depends on the business cost of missing a potential churn customer versus contacting a customer who was not going to churn.

---

## 💡 Business Insights & Recommendations

Based on the EDA and model findings, the following recommendations can help telecom businesses improve customer retention.

| Customer Segment | Business Recommendation |
|---|---|
| Month-to-Month Contract | Encourage longer-term contracts |
| New Customers | Introduce early retention programs |
| Fiber Optic Users | Review service quality and satisfaction |
| Electronic Check Users | Explore alternative payment methods |
| Customers Without Support Services | Promote online security and technical support |

### Business Value

The model can help businesses:

- Identify customers at higher risk of leaving.
- Prioritize retention campaigns.
- Improve customer satisfaction.
- Reduce potential customer loss.
- Support data-driven retention decisions.

Predictions should be treated as risk indicators rather than guaranteed outcomes.

---

## 📂 Project Structure

```text
Telco-Customer-Churn-Prediction/
│
├── Models/
│   ├── catboost_churn_model.cbm
│   └── selected_features.json
│
├── telco_proj.ipynb
│
├── Telco-Customer-Churn.csv
│
└── README.md
```

---

## 🚀 How to Run This Project

### 1. Clone the Repository

```bash
git clone https://github.com/sherif-git1104/Telco-Customer-Churn-Prediction.git
```

### 2. Navigate to the Project Directory

```bash
cd Telco-Customer-Churn-Prediction
```

### 3. Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn xgboost catboost jupyter
```

### 4. Launch Jupyter Notebook

```bash
jupyter notebook
```

### 5. Open the Notebook

Open:

```text
telco_proj.ipynb
```

Run the notebook cells to explore the complete Machine Learning workflow.

---

## ⚠️ Project Limitations

- The dataset represents a particular telecom customer population, so results may not generalize to every telecom business.
- The test set was used during model comparison and threshold analysis. Therefore, the reported results should be considered provisional rather than an independent final estimate.
- An untouched holdout dataset is recommended before real-world deployment.
- Model predictions indicate potential churn risk, not guaranteed customer behaviour.

---

## 🔮 Future Improvements

- Deploy the model using Streamlit or Flask.
- Build an interactive customer churn prediction application.
- Integrate a Power BI dashboard for business monitoring.
- Test the model on new customer data.
- Evaluate the model on an independent holdout dataset.
- Develop customer-specific retention strategies.

---

## 👨‍💻 Author

**Mohamed Sheriff P A**

Aspiring Data Analyst | Junior Data Scientist

GitHub: [sherif-git1104](https://github.com/sherif-git1104)

Project Repository: [Telco Customer Churn Prediction](https://github.com/sherif-git1104/Telco-Customer-Churn-Prediction)

---

⭐ If you find this project useful, consider giving the repository a star!