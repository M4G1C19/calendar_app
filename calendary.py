import pandas as pd
import os
from PyQt6.QtWidgets import QListWidget, QMessageBox

class Functions:
    def saveTask(self, text: str, full_date: str, listWidget: QListWidget):
        text = text.strip()
        
        if not text:
            QMessageBox.warning(None, "Ошибка", "Введите текст задачи!")
            return
            
        if not full_date:
            QMessageBox.warning(None, "Ошибка", "Выберите дату в календаре!")
            return

        new_data = {'Date': [full_date], 'Text': [text]}
        df = pd.DataFrame(new_data)
        
        file_exists = os.path.isfile("dateText.csv")
        df.to_csv('dateText.csv', index=False, mode="a", sep=";", 
                  header=not file_exists, encoding="utf-8-sig")

        item_text = f"[{full_date}] {text}"
        listWidget.addItem(item_text)