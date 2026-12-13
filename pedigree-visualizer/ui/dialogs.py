from __future__ import annotations

from PyQt6.QtWidgets import QDialog, QFormLayout, QLineEdit, QComboBox, QVBoxLayout
from PyQt6.QtWidgets import QCheckBox, QDialogButtonBox, QListWidget, QListWidgetItem
from PyQt6.QtWidgets import QLabel, QPlainTextEdit
from PyQt6.QtCore import Qt

from models.person import Person, Sex
from models.family import Family

class PersonDialog(QDialog):
    def __init__(self, parent=None, person: Person | None = None):
        super().__init__(parent)
        self.setWindowTitle("Новый человек" if person is None else "Редактирорвать человека")
        self._edit = person

        form = QFormLayout(self)
        self.name_edit = QLineEdit(person.name if person else "")
        self.sex_box = QComboBox()
        self.sex_box.addItem("Мужской", Sex.MALE)
        self.sex_box.addItem("Женский", Sex.FEMALE)
        if person:
            idx = self.sex_box.findData(person.sex)
            if idx >= 0:
                self.sex_box.setCurrentIndex(idx)

        self.affected_box = QCheckBox("Болен")
        self.affected_box.setChecked(person.affected if person else False)

        self.deceased_box = QCheckBox("Умер(ла)")
        self.deceased_box.setChecked(person.deceased if person else False)

        self.notes_edit = QPlainTextEdit(person.notes if person else "")
        self.notes_edit.setFixedHeight(60)

        form.addRow("Имя:", self.name_edit)
        form.addRow("Пол:", self.sex_box)
        form.addRow("", self.affected_box)
        form.addRow("", self.deceased_box)
        form.addRow("Заметки:", self.notes_edit)

        bb = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        form.addRow(bb)

    def get_person(self) -> Person:
        name = self.name_edit.text().strip() or "Без имени"
        sex = self.sex_box.currentData()
        affected = self.affected_box.isChecked()
        deceased = self.deceased_box.isChecked()
        notes = self.notes_edit.toPlainText().strip()

        if self._edit is not None:
            self._edit.name = name
            self._edit.sex = sex
            self._edit.affected = affected
            self._edit.deceased = deceased
            self._edit.notes = notes
            return self._edit

        return Person(
            id="",
            name=name,
            sex=sex,
            affected=affected,
            deceased=deceased,
            notes=notes,
        )

class FamilyDialog(QDialog):
    """Диалог создания семьи: отец + мать + дети."""

    def __init__(self, persons: dict[str, Person], parent=None):
        super().__init__(parent)
        self.setWindowTitle("Новая семья")
        self._persons = persons

        layout = QVBoxLayout(self)

        form = QFormLayout()
        self.father_box = QComboBox()
        self.mother_box = QComboBox()
        for p in persons.values():
            if p.sex == Sex.MALE:
                self.father_box.addItem(p.name, p.id)
            elif p.sex == Sex.FEMALE:
                self.mother_box.addItem(p.name, p.id)
        form.addRow("Отец:", self.father_box)
        form.addRow("Мать:", self.mother_box)
        layout.addLayout(form)

        layout.addWidget(QLabel("Дети (можно выбрать несколько, Ctrl+клик):"))
        self.children_list = QListWidget()
        self.children_list.setSelectionMode(
            QListWidget.SelectionMode.MultiSelection
        )
        for p in persons.values():
            item = QListWidgetItem(p.name)
            item.setData(Qt.ItemDataRole.UserRole, p.id)
            self.children_list.addItem(item)
        layout.addWidget(self.children_list)

        bb = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        layout.addWidget(bb)

    def get_family(self) -> Family:
        father_id = self.father_box.currentData()
        mother_id = self.mother_box.currentData()
        children_ids = [
            it.data(Qt.ItemDataRole.UserRole)
            for it in self.children_list.selectedItems()
        ]
        return Family(
            father_id=father_id,
            mother_id=mother_id,
            children_ids=children_ids,
        )