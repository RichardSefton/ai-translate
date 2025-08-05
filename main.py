from excel import ExcelReader
from translate import Translate


rw = ExcelReader('translations.xlsx')
rw.load_translation(sheet_name='english')

translater = Translate()
translater.set_tone('luxurious')
en_translations = translater.translate_list(rw.translations['english'], 'english')
fr_translations = translater.translate_list(rw.translations['english'], 'french')
de_translations = translater.translate_list(rw.translations['english'], 'german')
es_translations = translater.translate_list(rw.translations['english'], 'spanish')
it_translations = translater.translate_list(rw.translations['english'], 'italian')

rw.write_translation(sheet_name='english_luxurious', translations=en_translations)
rw.write_translation(sheet_name='french', translations=fr_translations)
rw.write_translation(sheet_name='german', translations=de_translations)
rw.write_translation(sheet_name='spanish', translations=es_translations)
rw.write_translation(sheet_name='italian', translations=it_translations)

print("Translations completed and saved to Excel file.")

