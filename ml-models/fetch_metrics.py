import requests

PROMETHEUS_URL = "http://prometheus:9090"

def get_metric(query="response_time_seconds_sum"):
    url = f"{PROMETHEUS_URL}/api/v1/query"
    
    response = requests.get(url, params={"query": query})
    data = response.json()

    try:
        value = float(data["data"]["result"][0]["value"][1])
        return value
    except:
        return None