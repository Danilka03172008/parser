class Document:
    def init(self, decision_number, decision_date,
                 case_number, location, judge):

        self.decision_number = decision_number
        self.decision_date = decision_date
        self.case_number = case_number
        self.location = location
        self.judge = judge

    def str(self):
        return (f"Решение №: {self.decision_number}\n"
                f"Дата: {self.decision_date}\n"
                f"Номер дела: {self.case_number}\n"
                f"Место: {self.location}\n"
                f"Судья: {self.judge}\n")