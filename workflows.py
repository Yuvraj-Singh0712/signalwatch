def health(status, latency):
    if status is None:
        return "timeout"

    if status < 200 or status >= 300:
        return "error"

    if latency > 500:
        return "slow"

    return "healthy"

def peak(samples):
    recent = samples[-3:]

    valid = []

    for value in recent:
        if value >= 0:
            valid.append(value)

    if len(valid) == 0:
        return None

    return max(valid)

def incidents(checks):
    return checks.count(False)
