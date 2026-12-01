from backend.monitoring.logger import log


def monitor(mae: float, threshold: float = 300.0) -> str:
    if mae > threshold:
        status = "Retraining Required"
    else:
        status = "Model Healthy"
    msg = f"Model Monitor | MAE={mae:.2f} | Threshold={threshold:.2f} | Status={status}"
    log(msg)
    print(status)
    return status
