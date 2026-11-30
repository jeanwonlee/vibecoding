def monthly_counts(loans):
    counts = {}
    for loan in loans:
        month = loan.borrowed_on.strftime("%Y-%m")
        counts[month] = counts.get(month, 0) + 1
    return dict(sorted(counts.items()))
