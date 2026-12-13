from __future__ import annotations
import os
import tempfile
import uuid

from PyQt6.QtWidgets import  QMainWindow, QWidget, QVBoxLayout, QHBoxLayout
from PyQt6.QtWidgets import  QPushButton, QTableWidget, QTableWidgetItem
from PyQt6.QtWidgets import QLabel, QMessageBox, QHeaderView
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt
from models.pedigree import Pedigree
from models.person import Sex
from services.visualizer import render_pedigree

from ui.dialogs import PersonDialog, FamilyDialog

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Визуализатор родословных")
        self.resize(1100, 720)

        self.pedigree = Pedigree(id=str(uuid.uuid4()), name = "Новая родословная")
        self._last_png_path: str | None = None

        self._build_ui()
        self._refresh_table()

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)

        buttons = QHBoxLayout()
        self.btn_add_person = QPushButton("Добавить человека")
        self.btn_add_family = QPushButton("Добавить семью")
        self.btn_show = QPushButton("Показать схему")
        buttons.addWidget(self.btn_add_person)
        buttons.addWidget(self.btn_add_family)
        buttons.addWidget(self.btn_show)
        buttons.addStretch()
        root.addLayout(buttons)

        body = QHBoxLayout()

        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["Имя", "Пол", "Статус", "Умер"])
        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(\
            QTableWidget.SelectionBehavior.SelectRows
        )
        body.addWidget(self.table, 1)

        self.preview = QLabel("Cхема будет здесь")
        self.preview.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.preview.setMinimumSize(420, 420)
        self.preview.setStyleSheet(
            "border: 1px solid #ccc; background: #fafafa; color:#888;"
        )
        body.addWidget(self.preview, 2)

        root.addLayout(body)

        self.btn_add_person.clicked.connect(self.on_add_person)
        self.btn_add_family.clicked.connect(self.on_add_family)
        self.btn_show.clicked.connect(self.on_show_scheme)

    def on_add_person(self):
        dlg = PersonDialog(self)
        if dlg.exec() != PersonDialog.DialogCode.Accepted:
            return
        person = dlg.get_person()
        self.pedigree.add_person(person)
        self._refresh_table()

    def on_add_family(self):
        if len(self.pedigree.persons) < 2:
            QMessageBox.warning(
                self, "Недостаточно данных",
                "Для создания семьи нужно минимум 2 человека (отец и мать)."
            )
            return
        dlg = FamilyDialog(self.pedigree.persons, self)
        if dlg.exec() != FamilyDialog.DialogCode.Accepted:
            return
        family = dlg.get_family()
        self.pedigree.add_family(family)
        QMessageBox.information(self,"Готово", "Семья добавлена.")
    def on_show_scheme(self):
        if not self.pedigree.persons:
            QMessageBox.information(
                self, "Пусто", "Сначала добавьте хотя бы одного человека."
            )
            return
        try:
            out_path = os.path.join(
                tempfile.gettempdir(), "pedigree_preview.png"
            )
            out_path = render_pedigree(self.pedigree, out_path) 
            self._last_png_path = out_path

            pix = QPixmap(out_path)
            if pix.isNull():
                raise RuntimeError(
                    f"Не удалось прочитать PNG по пути: {out_path}"
                )
            self.preview.setPixmap(
                pix.scaled(
                    self.preview.size(),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )
            self.statusBar().showMessage(f"Схема: {out_path}", 5000)
        except Exception as e:
            QMessageBox.critical(
                self, "Ошибка визуализации",
                f"{type(e).__name__}: {e}"
            )

    def _refresh_table(self):
        persons = list(self.pedigree.persons.values())
        self.table.setRowCount(len(persons))
        for row, p in enumerate(persons):
            self.table.setItem(row, 0, QTableWidgetItem(p.name))
            self.table.setItem(
                row, 1,
                QTableWidgetItem("М" if p.sex == Sex.MALE else "Ж")
            )
            self.table.setItem(
                row, 2,
                QTableWidgetItem("болен" if p.affected else "здоров")
            )
            self.table.setItem(
                row, 3,
                QTableWidgetItem("да" if p.deceased else "—")
            )