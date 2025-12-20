def validate(df):
    assert df.isnull().sum().sum() == 0
