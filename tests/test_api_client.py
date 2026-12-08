from unittest.mock import MagicMock, patch

from part1_api_calls.api_client import ApiClient


def fake_response(status, data=None):
    resp = MagicMock()
    resp.status_code = status
    resp.json.return_value = data
    return resp


def test_get_json_returns_data():
    client = ApiClient('https://example.test')
    with patch.object(client.session, 'request', return_value=fake_response(200, {'id': 1})):
        assert client.get_json('/users/1') == {'id': 1}

def test_retry_on_503_then_success():
    client = ApiClient('https://example.test')
    with patch.object(client.session, 'request', return_value=fake_response(503, {'id': 1})):
            assert client.get_json('/users/1') == {'id': 1}
    with patch.object(client.session, 'request', return_value=fake_response(200, {'id': 1})):
        assert client.get_json('/users/1') == {'id': 1}