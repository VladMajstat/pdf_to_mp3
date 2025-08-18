from gtts import gTTS
from art import tprint
import pdfplumber
from pathlib import Path

def pdf_to_mp3(file_path='test.pdf', language='ru'):

    # Перевірка: чи існує файл і чи він має розширення .pdf.
    if Path(file_path).is_file() and Path(file_path).suffix == '.pdf':
        
        #Виводимо назву файлу та повідомлення про початок обробки.
        print(f'[+] Original file:{Path(file_path).name}')
        print('[+] Processing...')

        #Відкриваємо PDF у двійковому режимі (rb)
        with pdfplumber.PDF(open(file=file_path, mode='rb')) as pdf:
            pages = [page.extract_text() for page in pdf.pages]
        
        text = ''.join(pages)
        text = text.replace('\n', '')
        
        #Створюємо об’єкт gTTS, який перетворює наш текст на аудіо
        my_audio = gTTS(text=text, lang=language, slow=False)
        file_name =Path(file_path).stem
        my_audio.save(f'{file_name}.mp3')

        #Повертаємо повідомлення про успішне збереження.
        return f'[+] {file_name}.mp3 saved successfuly!\n---Have a good day!---'

    else:
        #Якщо файл не існує або не .pdf, повертаємо повідомлення про помилку.
        return 'File not exists, check the file path!'

def main():
    tprint('PDF>>>TO>>>MP3', font='bulbhead')
    file_path = input("\nEnter a file's path: ")
    language = input("Choose language, for wxample 'en' or 'ru': ")
    print(pdf_to_mp3(file_path=file_path, language=language))

#Якщо скрипт запущений напряму
if __name__ == '__main__':
    main()
