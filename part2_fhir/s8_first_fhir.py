import requests
import time
import logging

BASE = 'http://localhost:8080/fhir'
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')


def get_post(path: str):
    url = BASE + path
    resp = requests.get(url, timeout=10)
    return resp.json()

def create_patient(path: str, headers: dict, body: dict):
    url = BASE + path
    retries = 3
    
    for attempt in range(1, retries + 1):
        try:
            resp = requests.post(url, 
                                headers = headers,
                                json=body,
                                timeout=10)
            resp.raise_for_status()
        except (requests.ConnectionError, requests.Timeout):
            resp = None
        
        if resp != None and resp.status_code < 500 and resp.status_code != 429:
            return resp
        logging.info('Attempt %s failed', attempt)
        time.sleep(2 ** attempt)

    raise RuntimeError('failed after ' + str(retries) + ' attempts')

def id_from_location(location: str):
    parts = location.split('/')
    return parts[5]


if __name__ == "__main__":
    data = get_post('/metadata')
    print('resource type: ' + data.get('resourceType'))
    print('version: ' + data.get('fhirVersion'))

    #post patient
    header = {
            'Content-Type': 'application/fhir+json',
            'Accept': 'application/fhir+json',
            'Prefer': 'return=representation'
        }

    body = {
            "resourceType": "Patient",
            "identifier": [
                {
                    "system": "http://hospital.example/mrn",
                    "value": "MRN-PY-1",
                }
            ],
            "name": [
                {
                    "family": "Test",
                    "given": ["Anna"],
                }
            ],
            "gender": "female",
            "birthDate": "1985-02-14",
        }
    
    resp = create_patient('/Patient', header, body)
    print(resp.status_code)
    location = resp.headers.get('Location')
    print(location)
    print(id_from_location(location))
    data: dict = resp.json()

    #get_patient_id = get_post('/Patient/' + data.get('id'))
    #print(get_patient_id)

    #get incorrect patient number 999999
    #get_patient = get_post('/Patient/999999')
    #print(get_patient['issue'][0])

    
