import requests
import time
import logging



BASE = 'http://localhost:8080/fhir'
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')

def read_patient(path: str):
    url = BASE + path
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    return resp

def delete_patient(path: str):
    url = BASE + path
    resp = requests.delete(url, timeout=10)
    resp.raise_for_status()
    return resp

def sample_body(family:str, given:str, system:str, value:str):
    return {
                "resourceType": "Patient",
                "identifier": [
                    {
                        "system": system,
                        "value": value,
                    }
                ],
                "name": [
                    {
                        "family": family,
                        "given": [given],
                    }
                ],
                "gender": "female",
                "birthDate": "1985-02-14",
            }

def upsert_patient(path:str, system:str, value:str, family:str, given:str):
    url = BASE + path
    resp = requests.put(url, 
                    params={'identifier': f'{system}|{value}'},
                    json = sample_body(family, given, system, value),
                    timeout=10)
    resp.raise_for_status()
    return resp

def create_patient(path:str, system:str, value:str, family:str, given:str):
    url = BASE + path
    resp = requests.post(url, 
                    params={'identifier': f'{system}|{value}'},
                    json = sample_body(family, given, system, value),
                    timeout=10)
    resp.raise_for_status()
    return resp

if __name__ == "__main__":
    # resp = read_patient('/Patient/1029')
    # print('Status code: ' + str(resp.status_code))
    # patient_data = resp.json()
    # print('Version id: ' + patient_data.get('meta').get('versionId'))
    # print(patient_data)

    #get number of versions
    # resp = read_patient('/Patient/1029/_history')
    # print(resp.json())
    
    #delete patient
    # resp = delete_patient('/Patient/1029/')
    # print(resp.status_code)
    # print(resp.json())

    # resp = upsert_patient('/Patient', 'http://hospital.example/mrn', 'Test-MRN-01', 'Andersson', 'Anna')
    # print(resp.status_code)
    # print(resp.json())
    resp = create_patient('/Patient', 'http://hospital.example/mrn', 'Test-MRN-01', 'Andersson', 'Anna')
    print(resp.status_code)
    print(resp.json())

    resp = read_patient('/Patient?identifier=http://hospital.example/mrn|Test-MRN-02')
    print(resp.json())
    #print(read_patient('/Patient'))