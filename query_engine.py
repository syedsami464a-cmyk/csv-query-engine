import pandas as pd
import numpy as np


class QueryEngine:

    def __init__(self, dataframe):
        self.df = dataframe

    # select columns
    def select(self, columns):
        return self.df[columns]

    def head_5(self):
        return self.df.head()

    def head_n(self, n):
        return self.df.head(n)

    def tail_5(self, n=5):
        return self.df.tail(n)

    def tail_n(self, n):
        return self.df.tail(n)

    def info(self):
        return self.df.info()

    def describe(self):
        return self.df.describe()

    def dtypes(self):
        return self.df.dtypes

    # checking null values
    def isNull(self):
        return self.df.isnull().sum()

    # checking for duplicates
    def isDuplicate(self):
        return self.df.duplicated().sum()

    # checking for white spaces
    def isWhiteSpace(self):
        return np.where(self.df.map(lambda x: isinstance(x, str) and x.isspace()))

    # cleaning process
    def dropNull(self):
        self.df.dropna(inplace=True)
        return self.df

    def fillna(self, value, column_name):
        self.df[column_name] = self.df[column_name].fillna(value)
        return self.df

    def dropDuplicate(self):
        self.df.drop_duplicates(inplace=True)
        return self.df

    def trimWhiteSpace(self):
        self.df = self.df.applymap(lambda x: x.strip() if isinstance(x, str) else x)
        return self.df

    # Filtering
    def filter(self, condition):
        return self.df.query(condition)

    def order_by(self, by, ascending=True):
        return self.df.sort_values(by=by, ascending=ascending)

    def group_by(self, by, agg_func):
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        return self.df.groupby(by)[numeric_cols].agg(agg_func)

    # Group by with multiple aggregations
    def group_by_multi(self, by, agg_dict):
        return self.df.groupby(by).agg(agg_dict)

    def pivot_table(self, index, columns, values, aggfunc='mean'):
        return pd.pivot_table(
            self.df,
            index=index,
            columns=columns,
            values=values,
            aggfunc=aggfunc
        )

    # Joins
    def inner_join(self, other_df, on):
        return self.df.join(other_df.set_index(on), on=on, how='inner')

    def outer_join(self, other_df, on):
        return self.df.join(other_df.set_index(on), on=on, how='outer')

    def left_join(self, other_df, on):
        return self.df.join(other_df.set_index(on), on=on, how='left')

    def right_join(self, other_df, on):
        return self.df.join(other_df.set_index(on), on=on, how='right')

    def cross_join(self, other_df, on):
        return pd.merge(self.df, other_df, on=on, how='cross')
