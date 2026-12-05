import requests


def status_codes(url: str):
    resp = requests.get(url, timeout=10)
    try:
        resp.raise_for_status()
    except requests.HTTPError as err:
        return err
    return resp.status_code

def time_out(url: str, duration: int):
    try:
        resp = requests.get(url, timeout=duration)
        return resp.status_code
    except requests.Timeout:
        return 'The server took too long to answer'

def connection_refuse(url: str):
    try:
        resp = requests.get(url, timeout=2)
        return resp.status_code
    except requests.ConnectionError as err:
        return err

def wrong_content(url: str):
    resp = requests.get(url, timeout=10)
    content_type = resp.headers.get('Content-Type', '')
    print('Content-Type:', content_type)
    if 'json' in content_type:
        return resp.json()
    else:
        return 'Not JSON, skipping'

def safe_get_json(url):
    try:
        resp = requests.get(url, timeout=5)
        #raise for status()
        resp.raise_for_status()
        # TODO: check that the Content-Type contains 'json', else return (None, message)
        # TODO: return (resp.json(), None)
        content_type = resp.headers.get('Content-Type', '')
        if 'json' in content_type:
            return resp.json(), 'None'
        else:
            return None, 'Its not json'
    except requests.Timeout:
        return None, 'timed out'
    # TODO: catch ConnectionError and HTTPError with their own messages
    except requests.ConnectionError:
        return None, 'Connection refused'
    except requests.HTTPError:
        return None, 'Wrong content'

if __name__ == "__main__":
    # print(status_codes('https://httpbin.org/status/404'))
    # print(status_codes('https://httpbin.org/status/503'))
    
    #check delay reponse
    # time_out_response = time_out('https://httpbin.org/delay/5', 2)
    # print(time_out_response)

    #check connection refused response
    #print(connection_refuse('http://localhost:9/'))

    #wrong content
    #print(wrong_content('https://httpbin.org/html'))

    #Get safe json
    print(safe_get_json('https://httpbin.org/html'))