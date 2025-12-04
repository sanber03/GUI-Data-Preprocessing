import numpy as np
import pandas as pd
import math
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import kstest
from scipy.stats import f_oneway
from scipy.stats import mannwhitneyu
from scipy.stats import shapiro
from scipy.stats import anderson
from scipy.stats import normaltest
from scipy import stats
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.feature_selection import chi2
from sklearn.feature_selection import SelectKBest,RFE
from sklearn.feature_selection import SelectFromModel
from sklearn.ensemble import RandomForestClassifier
from category_encoders.binary import BinaryEncoder
from sklearn.preprocessing import OrdinalEncoder,OneHotEncoder,LabelEncoder
from scipy.stats import pearsonr, spearmanr
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import SelectFromModel, VarianceThreshold, SelectKBest, f_classif
from sklearn.preprocessing import MinMaxScaler,StandardScaler,RobustScaler,KBinsDiscretizer
import category_encoders as ce

def remove_outliers_zscore(data):
    data_mean = data.mean()
    data_std = data.std()
    cut_off = data_std * 3
    lower, upper = data_mean - cut_off, data_mean + cut_off
    outliers = (data < lower) | (data > upper)
    return data[~outliers]

def skewness(data):
    statistic, pvalue = stats.skewtest(data)
    alpha = 0.05
    if pvalue < alpha:
        result = f"The data is non-normal (skewness statistic={statistic:.2f}, p-value={pvalue:.3f})."
    else:
        result = f"The data is normal (skewness statistic={statistic:.2f}, p-value={pvalue:.3f})."
    return result

def kurtosis_test(data):
    """
    Perform a kurtosis test on a dataset.
    """
    statistic, pvalue = stats.kurtosistest(data)
    alpha=0.05
    if pvalue < alpha:
        result = f"The data is non-normal (kurtosis statistic={statistic:.2f}, p-value={pvalue:.3f})."
    else:
        result = f"The data is normal (kurtosis statistic={statistic:.2f}, p-value={pvalue:.3f})."
    return result


def plot_float_columns(df):
    """
    Plot distribution plots for float columns in a DataFrame.
    """
    for col in df.select_dtypes('float'):
        plt.figure()
        sns.displot(df[col], kde=True, stat='density')


def plot_object_columns(df):
    """
    Plot pie charts for object columns in a DataFrame.
    """
    for col in df.select_dtypes('object'):
        plt.figure()
        df[col].value_counts().plot.pie()


def perform_kstest(data,distribution):
    """
    Perform Kolmogorov-Smirnov test on the data.

    """
    distribution='Normal'
    statistic, pvalue = stats.kstest(data, distribution)
    alpha = 0.05
    if pvalue < alpha:
        result = f"The data does not follow a {distribution} distribution (Kolmogorov-Smirnov statistic={statistic:.2f}, p-value={pvalue:.3f})."
    else:
        result = f"The data follows a {distribution} distribution (Kolmogorov-Smirnov statistic={statistic:.2f}, p-value={pvalue:.3f})."
    return result



def perform_shapiro_test(data, alpha=0.05):
    """
    Perform Shapiro-Wilk test on the data.

    """
    # Perform Shapiro-Wilk test
    stat, p_value = shapiro(data)

    # Conclusion
    if p_value < alpha:
        return 'Reject Null Hypothesis (Data does not follow a normal distribution)'
    else:
        return 'Do not Reject Null Hypothesis (Data follows a normal distribution)'



def perform_anderson_test(data, distribution='norm'):
    """
    Perform Anderson-Darling test on the data.

    """
    # Perform Anderson-Darling test
    result = anderson(data, dist=distribution)

    # Extract critical values and significance level
    statistic = result.statistic
    critical_values = result.critical_values
    significance_level = result.significance_level

    # Compare statistic with critical values
    for i, crit_val in enumerate(critical_values):
        if statistic < crit_val:
            conclusion = f'Do not Reject Null Hypothesis (Data follows a {distribution} distribution at {significance_level[i]} level of significance)'
            break
    else:
        conclusion = f'Reject Null Hypothesis (Data does not follow a {distribution} distribution)'

    return conclusion


def perform_normaltest(data, alpha=0.05):
    """
    Perform D'Agostino and Pearson's omnibus normality test on the data.

    """
    # Perform D'Agostino and Pearson's omnibus normality test
    stat, p_value = normaltest(data)

    # Conclusion
    if p_value < alpha:
        return 'Reject Null Hypothesis (Data does not follow a normal distribution)'
    else:
        return 'Do not Reject Null Hypothesis (Data follows a normal distribution)'



def perform_mannwhitneyu_test(batch_1, batch_2, alpha=0.05):
    """
    Perform Mann-Whitney U test between two batches of data.
    """
    # Perform Mann-Whitney U test
    stat, p_value = mannwhitneyu(batch_1, batch_2)
    
    # Print test statistics
    print('Statistics=%.2f, p=%.2f' % (stat, p_value))
    
    # Conclusion
    if p_value < alpha:
        return 'Reject Null Hypothesis (Significant difference between two samples)'
    else:
        return 'Do not Reject Null Hypothesis (No significant difference between two samples)'



def plot_heatmap(df, figsize=(10, 8)):
    """
    Plot a heatmap of the correlation matrix of a DataFrame.
    """
    plt.figure(figsize=figsize)
    sns.heatmap(df.corr(), annot=True, fmt=".2f")
    plt.show()


def perform_anova_test(df, column1, column2):

    """
    Perform one-way ANOVA test on two specified columns of a DataFrame.

    Parameters:
    - df (DataFrame): The DataFrame containing the data.
    - column1 (str): The name of the first column.
    - column2 (str): The name of the second column.

    """
    groups = [df[column1], df[column2]]
    f_statistic, p_value = f_oneway(*groups)

    result = f"F-Statistic: {f_statistic}\nP-value: {p_value}\n"
    alpha = 0.05
    if p_value < alpha:
        result += "Reject null hypothesis: There are significant differences between group means."
    else:
        result += "Fail to reject null hypothesis: There are no significant differences between group means."
    return result
def perform_independent_ttest(sample_A, sample_B, alpha=0.05):
    """
    Perform independent sample t-test between two samples.

    """
    # Perform independent sample t-test
    t_statistic, p_value = stats.ttest_ind(sample_A, sample_B)

    # Compute the degrees of freedom (df)
    df = len(sample_A) + len(sample_B) - 2

    # Calculate the critical t-value for a two-tailed test
    critical_t = stats.t.ppf(1 - alpha / 2, df)

    # Conclusion
    if abs(t_statistic) > critical_t:
        return 'Reject Null Hypothesis (Significant difference between two samples)'
    else:
        return 'Do not Reject Null Hypothesis (No significant difference between two samples)'


def perform_paired_ttest(data1, data2, alpha=0.05):
    """
    Perform paired sample t-test between two sets of paired samples.

    """
    # Perform paired sample t-test
    t_statistic, p_value = stats.ttest_rel(data1, data2)

    # Compute the degrees of freedom (df)
    df = len(data1) - 1

    # Calculate the critical t-value for a two-tailed test
    critical_t = stats.t.ppf(1 - alpha / 2, df)

    # Conclusion
    if abs(t_statistic) > critical_t:
        return 'Reject Null Hypothesis (Significant difference between paired samples)'
    else:
        return 'Do not Reject Null Hypothesis (No significant difference between paired samples)'


def select_k_best_features(X, y, k):
    """
    Select top k features using Chi-Square feature selection.

    Parameters:
    - X (array-like): The feature matrix.
    - y (array-like): The target vector.
    - k (int): The number of top features to select.

    """
    # Applying Chi-Square feature selection and selecting top k features
    chi2_selector = SelectKBest(chi2, k=k)
    X_new = chi2_selector.fit_transform(X, y)

    # Get selected features' column names
    selected_features = X.columns[chi2_selector.get_support()]

    return X_new, selected_features

def pearson(x, y):
    #Pearson algorithm
    r, p = pearsonr(x, y)
    return f"The Pearson correlation coefficient between the two columns is {r:.2f} with a p-value of {p:.2f}."

def spearman(x, y):
    #Spearman algorithm
    rho, p = spearmanr(x, y)
    return f"The Spearman rank correlation coefficient between the two columns is {rho:.2f} with a p-value of {p:.2f}."



def perform_pca_and_visualize(data, n_components=2):
    """
    Perform Principal Component Analysis (PCA) on the given dataset and visualize the results.

    """
    # Standardize the data
    scaler = StandardScaler()
    data_standardized = scaler.fit_transform(data)

    # Compute the covariance matrix
    covariance_matrix = np.cov(data_standardized, rowvar=False)

    # Compute the eigenvalues and eigenvectors
    eigenvalues, eigenvectors = np.linalg.eig(covariance_matrix)

    # Sort the eigenvalues in descending order
    sorted_indices = np.argsort(eigenvalues)[::-1]
    sorted_eigenvalues = eigenvalues[sorted_indices]

    # Choose the corresponding eigenvectors based on the sorted eigenvalues
    sorted_eigenvectors = eigenvectors[:, sorted_indices]

    # Take the first 'n_components' eigenvectors
    eigenvectors_selected = sorted_eigenvectors[:, :n_components]

    # Perform PCA using scikit-learn
    pca = PCA(n_components=n_components)
    pca_result = pca.fit_transform(data_standardized)

    # Convert PCA result to DataFrame
    pca_result_df = pd.DataFrame(pca_result, columns=[f"Principal Component {i}" for i in range(1, n_components + 1)])

    return pca_result_df




def plot_boxplot_numerical_columns(df):
    """
    Plot box plots for numerical columns in a DataFrame.

    """
    numerical_columns = df.select_dtypes(include=['float64', 'int64']).columns

    plt.figure(figsize=(12, 6))
    df[numerical_columns].boxplot()
    plt.title('Box plot of numerical columns')
    plt.xticks(rotation=45)  # Rotate x-axis labels for better readability
    plt.tight_layout()
    plt.show()


def handle_missing_values(df, method):
    if method == 'Drop Method':
        return df.dropna()
    elif method == 'Fill Mean':
        return df.fillna(df.mean())
    elif method == 'Fill Median':
        return df.fillna(df.median())
    elif method == 'Fill Mode':
        return df.fillna(df.mode().iloc[0])
    else:
        raise ValueError(f"Unknown method: {method}")

def remove_outliers(df, method):
    threshold=1.5
    if method == 'Z-Score Method':
        from scipy.stats import zscore
        return df[(zscore(df) < threshold).all(axis=1)]
    elif method == 'IQR Method':
        Q1 = df.quantile(0.25)
        Q3 = df.quantile(0.75)
        IQR = Q3 - Q1
        return df[~((df < (Q1 - 1.5 * IQR)) | (df > (Q3 + 1.5 * IQR))).any(axis=1)]
    else:
        raise ValueError(f"Unknown method: {method}")

def get_numerical_columns(df):
    return df.select_dtypes(include=['number']).columns.tolist()

def get_categorical_columns(df):
    return df.select_dtypes(exclude=['number']).columns.tolist()


def numerical_transformation(df, method):
    numerical_cols = get_numerical_columns(df)
    df_numerical = df[numerical_cols]

    if method == 'Min Max Normalization':
        scaler = MinMaxScaler()
    elif method == 'Z-score Standardization':
        scaler = StandardScaler()
    elif method == 'Discretization':
        scaler = KBinsDiscretizer(n_bins=10, encode='ordinal', strategy='uniform')
    elif method == 'Robust Scaling':
        scaler = RobustScaler()
    else:
        raise ValueError(f"Unknown method: {method}")

    df_numerical = scaler.fit_transform(df_numerical)
    df[numerical_cols] = df_numerical
    return df

def categorical_transformation(df, method):
    categorical_cols = get_categorical_columns(df)
    df_categorical = df[categorical_cols].copy()  # Work on a copy to avoid modifying the original DataFrame

    if method == 'Binary Encoding':
        encoder = ce.BinaryEncoder()
        df_categorical = encoder.fit_transform(df_categorical)
    elif method == 'Label Encoding':
        encoder = LabelEncoder()
        for col in df_categorical.columns:
            df_categorical[col] = encoder.fit_transform(df_categorical[col].astype(str))  # Convert to string
    elif method == 'One Hot Encoding':
        encoder = OneHotEncoder(drop='first', sparse_output=False)  # Use sparse_output=False to get a dense array
        df_categorical = encoder.fit_transform(df_categorical)
        df_categorical = pd.DataFrame(df_categorical, columns=encoder.get_feature_names_out(categorical_cols))
    elif method == 'Ordinal Encoding':
        encoder = OrdinalEncoder()
        df_categorical = encoder.fit_transform(df_categorical)
        df_categorical = pd.DataFrame(df_categorical, columns=categorical_cols)
    else:
        raise ValueError(f"Unknown method: {method}")

    df = df.drop(columns=categorical_cols).join(df_categorical)   
    return df


def feature_selection(df, method, target_col):
    if method == 'Correlation':
        corr = df.corr()
        return corr[target_col].abs().sort_values(ascending=False)
    elif method == 'Variance Threshold':
        selector = VarianceThreshold()
        selector.fit(df)
        return df[df.columns[selector.get_support(indices=True)]]
    elif method == 'Random Forest Classifier':
        X = df.drop(target_col, axis=1)
        y = df[target_col]
        model = RandomForestClassifier()
        model.fit(X, y)
        selector = SelectFromModel(model)
        X_selected = selector.fit_transform(X, y)
        return pd.DataFrame(X_selected, columns=X.columns[selector.get_support(indices=True)])
    else:
        raise ValueError(f"Unknown method: {method}")
