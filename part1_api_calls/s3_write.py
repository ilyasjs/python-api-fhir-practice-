import requests

def check_response(url: str, json_params: dict):
    resp = requests.post(url,
        json=json_params,
        timeout=10)
    resp.raise_for_status()
    data = resp.json()
    sent_payload = data.get('json')
    content_type = data.get('headers',{}).get('Content-Type')
    return [sent_payload, content_type]

def create_post(url: str, json_params: dict):
    resp = requests.post(url,
            json=json_params,
            timeout=10)
    resp.raise_for_status()
    status_code = resp.status_code
    data = resp.json()
    created_id = data.get('id')
    return [status_code, created_id, data]

def replace_post(url: str, json_params: dict):
    resp = requests.put(url,
            json=json_params,
            timeout=10)
    resp.raise_for_status()
    status_code = resp.status_code
    data = resp.json()
    modified_id = data.get('id')
    return [status_code, modified_id, data]

def patch_post(url: str, json_params: dict):
    resp = requests.patch(url,
            json=json_params,
            timeout=10)
    resp.raise_for_status()
    status_code = resp.status_code
    data = resp.json()
    modified_id = data.get('id')
    return [status_code, modified_id, data]

def delete_post(url: str):
    resp = requests.delete(url, timeout=10)
    resp.raise_for_status()
    return resp.status_code

def get_post(url: str):
    resp = requests.get(url, timeout=10)
    return resp.status_code
    
if __name__ == "__main__":
    #check what you send
    response = check_response('https://httpbin.org/post', {'title': 'hello'})
    for value in response:
        print(value) 

    #create post
    values = create_post('https://jsonplaceholder.typicode.com/posts',
       {'title': 'My post','body': 'Some text','userId': 1})
    for value in values:
        print(value)

    #replace post
    values = replace_post('https://jsonplaceholder.typicode.com/posts/1',
           {'id': 1, 'title': 'My changed post','body': 'modified text','userId': 1})
    for value in values:
        print(value)

    #patch post
    values = patch_post('https://jsonplaceholder.typicode.com/posts/1',
            {'title': 'New title'})
    for value in values:
        print(value)

    #delete post
    print(delete_post('https://jsonplaceholder.typicode.com/posts/1'))

    #get post
    print(get_post('https://jsonplaceholder.typicode.com/posts/101'))
        
    