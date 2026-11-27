def should_optimize(predicted_label, confidence, cpu=None, ram=None):

    # Case 1: High confidence → allow
    if predicted_label == "HIGH" and confidence > 0.6:
        return True

    # Case 2: RAM high → allow
    if ram is not None and ram > 80:
        return True

    # Case 3: CPU high → allow
    if cpu is not None and cpu > 75:
        return True

    return False