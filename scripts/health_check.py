import requests
import sys
import time

def check_health(url, retries=5, delay=5):
    for i in range(retries):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                print(f"Health check passed for {url}")
                return True
            else:
                print(f"Health check failed for {url} with status code: {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"Attempt {i+1}/{retries} failed: {e}")
        time.sleep(delay)
    return False

if __name__ == "__main__":
    if check_health("http://localhost:8000/api/health/ready"):
        sys.exit(0)
    else:
        sys.exit(1)
