import time
import requests
import logging

logging.basicConfig(level=logging.CRITICAL, format='%(asctime)s %(levelname)s %(message)s')


def get_with_retry(url, retries=3):
    for attempt in range(1, retries + 1):
        try:
            resp = requests.get(url, timeout=5)
        except (requests.ConnectionError, requests.Timeout):
           resp = None

        if resp is not None and resp.status_code < 500 and resp.status_code != 429:
            return resp
        logging.critical('attempt %s failed', attempt)
        time.sleep(2 ** attempt)

    raise RuntimeError('failed after ' + str(retries) + ' attempts')

def request_with_retry(method, url, retries=3,**kwargs):
    method = method.upper()
    resp = requests.request(method, url, timeout=10, **kwargs)
    resp.raise_for_status()
    return resp

if __name__ == "__main__":
    response = get_with_retry('https://httpbin.org/status/503')
    print(response)
    #response = get_with_retry('http://localhost:9/')
    #print(response)

    # resp = request_with_retry('get','https://httpbin.org/get',params={'a': 1})
    # print(resp.status_code)
    # print(resp.json()['args'])

    # resp = request_with_retry('post', 'https://httpbin.org/post', json={'x': 1})
    # print(resp.status_code)
    # print(resp.json()['json'])