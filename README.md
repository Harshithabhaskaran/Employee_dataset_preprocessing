
# 🧠 Employee Leave Prediction – Data Preprocessing Pipeline

## 📁 Project Overview

This project involves preprocessing an employee dataset to prepare it for machine learning modeling. The target variable is **`LeaveOrNot`**, indicating whether an employee will leave the company. Key preprocessing tasks include handling missing values, encoding categorical variables, scaling features, and removing outliers.

---

## 📊 Dataset Summary

- **Original Dataset Shape**: 4653 rows × 9 columns  
- **Final Dataset Shape after Cleaning**: 4644 rows × 11+ columns  
- **Target Column**: `LeaveOrNot` (Binary: 0 = Stay, 1 = Leave)

---

## 🧹 Preprocessing Steps

### 1. **Load and Explore Data**
- Checked for null values and data types using `.info()` and `.isnull().sum()`
- Dropped rows with missing values (9 rows dropped)

### 2. **Handle Categorical Variables**
- Encoded:
  - `Gender`: Binary (0 = Male, 1 = Female)
  - `EverBenched`: Binary (0 = No, 1 = Yes)
  - `Education`: One-hot encoding → `Education_Masters`, `Education_PHD`
  - `City`: One-hot encoding → `City_New Delhi`, `City_Pune`

### 3. **Feature Scaling**
- Scaled numerical features (`Age`, `ExperienceInCurrentDomain`) using **StandardScaler** (mean = 0, std = 1)

### 4. **Outlier Detection & Removal**
- Used **boxplots** to visualize outliers in `Age` and `ExperienceInCurrentDomain`
- Removed extreme outliers to avoid skewing the model

---

## ✅ Final Dataset Columns

| Column | Description |
|--------|-------------|
| `JoiningYear` | Year employee joined |
| `PaymentTier` | Job level or tier |
| `Age` | Scaled (Standardized) |
| `Gender` | 0 = Male, 1 = Female |
| `EverBenched` | 0 = No, 1 = Yes |
| `ExperienceInCurrentDomain` | Scaled (Standardized) |
| `Education_*` | One-hot encoded education levels |
| `City_*` | One-hot encoded cities |
| `LeaveOrNot` | Target variable |

---

## 📌 Ready for Modeling

The cleaned dataset is now:
- **Numerical**
- **Free of missing values**
- **Scaled appropriately**
- **Outlier-reduced**



