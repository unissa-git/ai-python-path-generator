def generate_learning_path(raw_data):
    weeks = []
    for i, item in enumerate(raw_data, start=1):
        weeks.append({
            "week": i,
            "title": item["title"],
            "explanation": item["explanation"],
            "topics": item["topics"],
            "mcq": item["mcq"]
        })
    return weeks
