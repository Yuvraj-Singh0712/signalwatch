def health(status, latency):
    if status is None:
        return "timeout"

    if status < 200 or status >= 300:
        return "error"

    if latency > 500:
        return "slow"

    return "healthy"

def peak(samples):
    return max(samples, default=None)

def incidents(checks):
    return checks.count(False)
