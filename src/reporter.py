class DataFrameReporter:
    def __init__(self, float_format='0.05f', percent_format='0.02%', include_all=False):
        self.float_format = float_format
        self.percent_format = percent_format
        self.include_all = include_all

    def show_report(self, df, title=None):
        if title is not None:
            print(title)# добавьте в класс метод show_report
        
        cols_count = df.shape[1]
        rows_count = df.shape[0]
        duplicates_count = df.duplicated().sum()
        duplicates_share = df.duplicated().mean()

        formatted_share = format(duplicates_share, self.percent_format)