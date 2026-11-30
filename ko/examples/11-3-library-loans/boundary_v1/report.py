from .loan_source import load_loans
from .monthly import monthly_counts

def summarize(path):
    loans = load_loans(path)
    return {"monthly": monthly_counts(loans),
            "distinct_books": len({loan.book_id for loan in loans})}
