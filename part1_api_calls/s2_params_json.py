import requests


def get_posts(user_id: int):
    params = {"userId" : user_id}
    resp = requests.get('https://jsonplaceholder.typicode.com/posts',
                    params=params,
                    timeout=10)
    resp.raise_for_status()
    return resp.json() #parse json into python data

def get_post_titles(user_id: int):
    titles = []
    posts = get_posts(user_id)

    for post in posts:
        titles.append(post["title"])
    return titles

def get_headers():
    headers = {'X-Demo': 'hello','Accept': 'application/json'}
    resp = requests.get('https://httpbin.org/headers',
            headers=headers,
            timeout=10)
    resp.raise_for_status()
    return resp.json()['headers']

def sample_bundle():
    return {
        'resourceType': 'Bundle',
        'entry': [
            {
                'resource': {
                    'id': '1',
                    'name': [{'family': 'Andersson'}],
                }
            },
            {
                'resource': {
                    'id': '2',
                    'name': [{'family': 'Berg', 'given': ['Johan', 'Andreas']}],
                }
            },
        ],
    }

def get_patients(bundle):
    patient_list = []
    for entry in bundle.get('entry', []):
        patient_list.append(entry['resource'])

    return patient_list

def patient_ids():
    patient_list = get_patients(sample_bundle())

    ids = []
    for patient in patient_list:
        ids.append(patient['id'])
    return ids

def patient_names():
    patients = get_patients(sample_bundle())
    patient_name_list = []

    for patient in patients:
        names = patient.get('name', [])
        id = patient.get('id')
        if not names:
            patient_name_list.append(
                f"Patient name missing for id {patient.get('id')}")
        for name in names:
            family = name.get('family', '')
            given_names = name.get('given', [])
            given = ' '.join(given_names)
            if family or given:
                patient_name_list.append(f"{family}, {given}")
            else:
                patient_name_list.append(f"Patient name missing for id {id}")

    return patient_name_list

if __name__ == "__main__":
    print(len(get_posts(1)))

    print(get_post_titles(1))
    print(get_post_titles(2))

    print(get_headers()) #print headers

    ids = patient_ids() #get the list of IDs
    for id in ids:
        print(id) #print each ID

    patient_name_list = patient_names()
    for name in patient_name_list:
        print(name)
    

    