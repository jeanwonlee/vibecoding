import csv
from dataclasses import dataclass
from datetime import date, datetime

@dataclass(frozen=True)
class Loan:
    book_id: str
    borrowed_on: date

def load_loans(path):
    with open(path, encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if not {"book_id", "loan_date"}.issubset(reader.fieldnames or []):
            raise ValueError("필수 열이 없습니다")
        loans = []
        for row in reader:
            book_id = (row.get("book_id") or "").strip()
            raw_day = (row.get("loan_date") or "").strip()
            if not book_id:
                raise ValueError("도서 번호가 없습니다")
            day = datetime.strptime(raw_day, "%Y-%m-%d").date()
            loans.append(Loan(book_id, day))
        return loans
