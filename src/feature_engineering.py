def select_features(df):

    X = df[['Age',
            'Annual Income (k$)',
            'Spending Score (1-100)']]

    return X