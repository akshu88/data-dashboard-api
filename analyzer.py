import io, base64
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns 

def analyze_csv(data):
    col = data.columns
    unique_col = []
    for column in data.columns:
        print(column, data[column].nunique())

        if data[column].nunique() != len(data):
            unique_col.append(column)
    

    numerical_col = []
    for column in data.columns:
        print(column, data[column].nunique())
        if (data[column].dtype == 'int64' or data[column].dtype == 'float64') and data[column].nunique() != len(data):
            numerical_col.append(column)

    correlation = data[numerical_col].corr()
    sns.heatmap(correlation)
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    image_bytes = buffer.read()
    heatmap = base64.b64encode(image_bytes).decode('utf-8')
    plt.close()
    print(correlation)
    

    categorical_col = []
    for column in data.columns:
        print(column, data[column].dtype)
        if data[column].dtype == 'str' and data[column].nunique() != len(data):
            categorical_col.append(column)

    categorical_stats = {}
    for column in categorical_col:
        categorical_stats[column] = data[column].value_counts().head(5).to_dict()
        print("Categorical columns found:", categorical_col)


    histograms = {}
    for column in numerical_col:
        plt.hist(data[column])
        buffer = io.BytesIO()
        plt.savefig(buffer, format='png')
        buffer.seek(0)
        image_bytes = buffer.read()
        histograms[column] = base64.b64encode(image_bytes).decode('utf-8')
        plt.close()

    bar_charts = {}
    for column in categorical_col:
        counts = data[column].value_counts().head(5)
        if data[column].nunique() < 20 :
            plt.bar(counts.index, counts.values)
            buffer = io.BytesIO()
            plt.savefig(buffer, format='png')
            buffer.seek(0)
            image_bytes = buffer.read()
            bar_charts[column] = base64.b64encode(image_bytes).decode('utf-8')
            plt.close()

    pairs = []
    for i in range(len(correlation.columns)):
        for j in range(i+1, len(correlation.columns)):
            col1 = correlation.columns[i]
            col2 = correlation.columns[j]
            value = correlation.iloc[i,j]
            pairs.append((col1,col2,value))
    pairs.sort(key=lambda pair:abs(pair[2]), reverse = True)
    top_5_correlations = pairs[:5]
    print(top_5_correlations)

    results = {
        "columns": list(col),
        "shape": data.shape,
        "missing_values": data.isnull().sum().to_dict(),
        "data_types": data.dtypes.astype(str).to_dict(),
        "numeric_stats": data[unique_col].describe(),
        "categorical_stats": categorical_stats,
        "correlation": correlation,
        "histograms": histograms,
        "bar_charts": bar_charts,
        "heatmaps": heatmap,
        "top_correlations": top_5_correlations
    }
    
    # return data.shape
    return results

