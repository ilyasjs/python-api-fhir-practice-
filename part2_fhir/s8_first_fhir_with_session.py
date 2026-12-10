import logging
import requests
import time

log = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')

class ApiClient:
    def __init__(self,base_url):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()

    def request(self, method, path, retries=3, **kwarg):
        url = self.base_url + path
        method = method.upper()

        for attempt in range(1, retries + 1):
            try:
                resp = self.session.request(method, url, timeout=10, **kwarg)
            except (requests.ConnectionError, requests.Timeout):
                resp = None

            if resp != None and resp.status_code < 500 and resp.status_code != 429:
                return resp
            logging.info('Attempt %s failed', attempt)
            time.sleep(2 ** attempt)

        raise RuntimeError('failed after ' + str(retries) + ' attempts')

    def get_patient(self, path, **kwarg):
        resp = self.request('get', path)
        resp.raise_for_status()
        return resp.json()

    def headers_for_post(self):
        return {
            'Content-Type': 'application/fhir+json',
            'Accept': 'application/fhir+json',
            'Prefer': 'return=representation'
        }
    
    def sample_body(self):
        return {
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
    
    def post_patient(self, path, **kwarg):
        resp = self.request('post', path, headers = self.headers_for_post(), json=self.sample_body(), **kwarg)
        resp.raise_for_status()
        return resp


if __name__ == "__main__":
    # resp_json = (ApiClient('http://localhost:8080/fhir').
    #             get_patient('/metadata'))
    # print(resp_json['resourceType'])
    # print(resp_json['fhirVersion'])

    # resp_created = (ApiClient('http://localhost:8080/fhir').
    #                   post_patient('/Patient'))
    # print(resp_created.status_code)
    # print(resp_created.headers.get('Location'))
    # created_id = resp_created.json()['id']

    # get_patient_with_id: dict = (ApiClient('http://localhost:8080/fhir').
    #             get_patient('/Patient/' + created_id))
    # print('Faimily name: ' + get_patient_with_id['name'][0]['family'])
    # given_names:list = get_patient_with_id['name'][0]['given']
    # print('Given name: ' + " ".join(given_names))
    # print(get_patient_with_id)

    #catch error for unknown patient
    try:
        get_patient = (ApiClient('http://localhost:8080/fhir').
                get_patient('/Patient/999999'))
    except requests.HTTPError as err:
        resp = err.response
        print('Status: ' +  str(resp.status_code))
        issue = resp.json().get("issue", [{}])[0]
        print("404 issue:", issue.get("diagnostics") or issue.get("details", {}).get("text"))

    # 2. POST patient with 'gender': 'banana' -> 400 OperationOutcome
    bad_patient = {
        "resourceType": "Patient",
        "name": [{"family": "Test", "given": ["Anna"]}],
        "gender": "banana",
    }
    client = ApiClient("http://localhost:8080/fhir")
    try:
        client.request(
            "POST",
            "/Patient",
            headers=client.headers_for_post(),
            json=bad_patient,
        ).raise_for_status()
    except requests.HTTPError as err:
        resp = err.response
        print("400 status:", resp.status_code)
        issue = resp.json().get("issue", [{}])[0]
        print("400 issue:", issue.get("diagnostics") or issue.get("details", {}).get("text"))


    
    