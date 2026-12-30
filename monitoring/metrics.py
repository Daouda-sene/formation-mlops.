def calculate_model_status(accuracy, threshold=0.90):
    if accuracy >= threshold:
        return "Model performance is acceptable"
    return "Model performance is below threshold"
