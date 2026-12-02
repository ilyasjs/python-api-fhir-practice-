import requests

resp = requests.get('https://jsonplaceholder.typicode.com/users/1', timeout=10)

status_code = resp.status_code
print(status_code)
print(resp.headers['Content-Type'])
print(resp.text[:200])
if resp.ok:
    user = resp.json()
    print(type(user))
    print(user['name'], user['email'])
    print(user['address']['city'])   #get city
    print(user['company']['name'])
else:
    print("not found")

params = {'a' : '1', 'b' : 'two'}
resp = requests.get('https://httpbin.org/get', params=params, timeout=10)
print(resp.url)
print(resp.json()['args'])
