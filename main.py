import sys
import datetime
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QTextEdit, QWidget, QPushButton, 
                             QListWidget, QLabel, QMessageBox, QGridLayout, 
                             QButtonGroup, QVBoxLayout, QHBoxLayout)
from calendary import Functions

class CalendarApp(QWidget):
    def __init__(self):
        super().__init__()
        self.func = Functions()
        
        today = datetime.date.today()
        self.current_month = today.month
        self.current_year = today.year
        
        self.month_dict = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 
                           7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
        self.months_ru = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь", 
                          "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]

        self.initUI()

    def is_leap_year(self, year):
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    def get_days_in_month(self, month, year):
        if month == 2 and self.is_leap_year(year):
            return 29
        return self.month_dict.get(month, 30)

    def initUI(self):
        self.setWindowTitle("Планировщик задач")
        self.resize(450, 600)
        main_layout = QVBoxLayout(self)

        nav_layout = QHBoxLayout()
        self.btn_prev = QPushButton("←")
        self.btn_next = QPushButton("→")
        self.lbl_month_year = QLabel()
        
        self.lbl_month_year.setStyleSheet("font-size: 18px; font-weight: bold;")
        self.btn_prev.setFixedSize(40, 40)
        self.btn_next.setFixedSize(40, 40)
        self.btn_prev.setStyleSheet("font-size: 18px; background: transparent; border: none;")
        self.btn_next.setStyleSheet("font-size: 18px; background: transparent; border: none;")
        
        nav_layout.addWidget(self.btn_prev)
        nav_layout.addStretch()
        nav_layout.addWidget(self.lbl_month_year)
        nav_layout.addStretch()
        nav_layout.addWidget(self.btn_next)
        
        main_layout.addLayout(nav_layout)

        self.days_grid = QGridLayout()
        self.button_group = QButtonGroup(self)
        main_layout.addLayout(self.days_grid)

        self.btn_prev.clicked.connect(self.prev_month)
        self.btn_next.clicked.connect(self.next_month)

        tasks_layout = QHBoxLayout()
        self.lineEdit = QTextEdit()
        self.lineEdit.setMaximumHeight(50)
        self.pushButton = QPushButton('Добавить задачу')
        self.pushButton.setStyleSheet("background-color: #ff5500; color: white; font-weight: bold; padding: 5px;")
        
        tasks_layout.addWidget(self.lineEdit)
        tasks_layout.addWidget(self.pushButton)
        main_layout.addLayout(tasks_layout)

        self.listWidget = QListWidget()
        main_layout.addWidget(self.listWidget)

        self.update_calendar()

        self.pushButton.clicked.connect(self.add_task)

    def update_calendar(self):
        for i in reversed(range(self.days_grid.count())): 
            self.days_grid.itemAt(i).widget().setParent(None)

        self.lbl_month_year.setText(f"{self.months_ru[self.current_month - 1]} {self.current_year}")

        labels = ['ПН', 'ВТ', 'СР', 'ЧТ', 'ПТ', 'СБ', 'ВС']
        for col, text in enumerate(labels):
            lbl = QLabel(text)
            lbl.setStyleSheet("font-weight: bold; color: #888;")
            lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.days_grid.addWidget(lbl, 0, col)

        first_day_weekday = datetime.date(self.current_year, self.current_month, 1).weekday()
        
        prev_month = self.current_month - 1 if self.current_month > 1 else 12
        prev_year = self.current_year if self.current_month > 1 else self.current_year - 1
        days_in_prev = self.get_days_in_month(prev_month, prev_year)
        
        days_in_curr = self.get_days_in_month(self.current_month, self.current_year)
        
        next_month = self.current_month + 1 if self.current_month < 12 else 1
        next_year = self.current_year if self.current_month < 12 else self.current_year + 1

        start_month = [days_in_prev - first_day_weekday + i + 1 for i in range(first_day_weekday)]
        mid_month = [i for i in range(1, days_in_curr + 1)]
        end_month = [i for i in range(1, 43 - len(start_month) - len(mid_month))]

        button_list = start_month + mid_month + end_month

        for i, day in enumerate(button_list):
            date_button = QPushButton(str(day))
            date_button.setCheckable(True)
            
            date_button.setStyleSheet("""
                QPushButton {
                    background-color: transparent;
                    border: none;
                    font-size: 14px;
                    padding: 8px;
                }
                QPushButton:hover {
                    background-color: #e0e0e0;
                    border-radius: 15px;
                }
                QPushButton:checked {
                    background-color: #ff5500;
                    color: white;
                    border-radius: 15px;
                    font-weight: bold;
                }
            """)
            
            if i < len(start_month) or i >= len(start_month) + len(mid_month):
                date_button.setStyleSheet("background-color: transparent; border: none; color: #ccc;")
                date_button.setCheckable(False)
            else:
                self.button_group.addButton(date_button)
                
            self.days_grid.addWidget(date_button, i // 7 + 1, i % 7)

    def prev_month(self):
        self.current_month -= 1
        if self.current_month < 1:
            self.current_month = 12
            self.current_year -= 1
        self.update_calendar()

    def next_month(self):
        self.current_month += 1
        if self.current_month > 12:
            self.current_month = 1
            self.current_year += 1
        self.update_calendar()

    def add_task(self):
        selected_btn = self.button_group.checkedButton()
        if selected_btn is None:
            QMessageBox.warning(self, "Ошибка", "Сначала выберите дату в календаре!")
            return
        
        day = selected_btn.text()
        full_date = f"{day}.{self.current_month:02d}.{self.current_year}"
        
        self.func.saveTask(self.lineEdit.toPlainText(), full_date, self.listWidget)
        self.lineEdit.clear()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = CalendarApp()
    ex.show()
    sys.exit(app.exec())
