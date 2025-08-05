import pandas as pd

df = pd.read_excel('translations.xlsx', sheet_name='english')

text_list = list(df.iloc[:, 0])

class ExcelReader:
    def __init__(self, file_path):
        if not isinstance(file_path, str):
            file_path = 'translations.xlsx'
        if not file_path.endswith('.xlsx'):
            raise ValueError("File must be an Excel file with .xlsx extension")
        
        self.file_path = file_path
        self.translations = {
            'english': [],
            'spanish': [],
            'french': [],
            'german': [],
            'italian': []
        }

    def load_translation(self, sheet_name='english'):
        df = pd.read_excel(self.file_path, sheet_name=sheet_name)
        self.translations[sheet_name] = df.iloc[:, 0].tolist()

    def write_translation(self, sheet_name='english', translations=[]):
        df = pd.DataFrame(translations)
        # Use the existing file and update the specified sheet
        with pd.ExcelWriter(self.file_path, engine='openpyxl', mode='a') as writer:
            try:
                df.to_excel(writer, sheet_name=sheet_name, index=False)
            except ValueError:
                # If the sheet already exists, we need to remove it first
                writer.book.remove(writer.book[sheet_name])
                df.to_excel(writer, sheet_name=sheet_name, index=False)
        print(f"Translations written to {self.file_path} in sheet '{sheet_name}'")


