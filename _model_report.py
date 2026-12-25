def report(data, score_col, cutoff):
    """Show how many transactions are flagged and how much fraud is caught."""
    flagged = data[score_col] >= cutoff
    caught = data.loc[flagged, "is_fraud"].sum()
    print(f"Flagged: {flagged.sum():,} of {len(data):,}")
    print(f"Recall: {caught / data['is_fraud'].sum():.1%} of fraud caught")
    print(f"Precision: {caught / flagged.sum():.1%} of flags are fraud")