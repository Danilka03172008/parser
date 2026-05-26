import re
from document import Document


class DecisionParser:

    @staticmethod
    def parse_text(text):

        decision_number = None
        decision_date = None
        case_number = None
        location = None
        judge = None

        # Номер решения
        match = re.search(r'РЕШЕНИЕ\s№?\s([\w-/]+)', text, re.IGNORECASE)
        if match:
            decision_number = match.group(1)

        # Дата решения
        match = re.search(r'(\d{1,2}\s+[а-яА-Я]+\s+\d{4}\s+года)', text)
        if match:
            decision_date = match.group(1)

        # Номер дела
        match = re.search(r'Дело\s№\s([\w-/]+)', text)
        if match:
            case_number = match.group(1)

        # Место принятия решения
        match = re.search(r'г.\s([А-Яа-я- ]+)', text)
        if match:
            location = match.group(1)

        # Судья
        match = re.search(r'Судья\s([А-ЯЁA-Z][а-яёa-z]+\s*[А-ЯЁA-Z].[А-ЯЁA-Z].)', text)
        if match:
            judge = match.group(1)

        return Document(
            decision_number,
            decision_date,
            case_number,
            location,
            judge
        )