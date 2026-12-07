import logging
import requests
import time


log = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')


class ApiClient:
    def __init__(self, base_url, token=None):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.session.headers.update({'Accept': 'application/json'})
        if token:
            self.session.headers['Authorization'] = 'Bearer ' + token

    def request(self, method, path, retries=3, **kwargs):
        url = self.base_url + path

        for attempt in range(1, retries + 1):
            try:
                resp = self.session.request(method, url, timeout=10, **kwargs)
            except (requests.ConnectionError, requests.Timeout):
                resp = None
    
            if resp is not None and resp.status_code < 500 and resp.status_code != 429:
                return resp
            logging.info('attempt %s failed', attempt)
            time.sleep(2 ** attempt)
        
        raise RuntimeError('failed after ' + str(retries) + ' attempts')

    def get_json(self, path, **kwargs):
        resp = self.request('GET', path, **kwargs)
        resp.raise_for_status()
        return resp.json()

    def get_all(self, path, page_size=10, max_pages=50):
        items = []
        for page in range(1, max_pages + 1):
            resp = self.request('GET', path, params={'_page': page, '_limit': page_size})
            batch = resp.json()
            if not batch:
                break
            items.extend(batch)
        return items

if __name__ == "__main__":
    # user = ApiClient('https://jsonplaceholder.typicode.com').get_json('/users/1')
    # print(user)
    # response = ApiClient('https://jsonplaceholder.typicode.com').request('POST','/posts', json={'title': 'x', 'body': 'y', 'userId': 1})
    # print(response)
    # #Bearer token
    # authenticate = ApiClient('https://httpbin.org', token='').get_json('/bearer')
    # print(authenticate)
    pagination = (ApiClient('https://jsonplaceholder.typicode.com')
     .get_all('/posts'))

    print(len(pagination))
    print(pagination[20]['title'])
