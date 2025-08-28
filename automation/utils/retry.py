from tenacity import retry, stop_after_attempt, wait_fixed

def flaky(max_attempts=3, wait_seconds=1):
    return retry(stop=stop_after_attempt(max_attempts), wait=wait_fixed(wait_seconds))
