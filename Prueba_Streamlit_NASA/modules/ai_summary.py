def summarize_results(df):
    if df.empty:
        return "No data to summarize."
    return (
        f"Found {len(df)} studies related to your query. "
        "Most publications focus on the effects of microgravity on biological systems, "
        "highlighting physiological and molecular changes observed in various organisms. "
        "Data suggest strong emphasis on rodent and plant studies aboard the ISS."
    )
