from unittest.mock import Mock

import pytest
from boinc_client import Boinc


@pytest.mark.parametrize("transfers", [[], [{"name": "wu.zip", "status": "0"}]])
def test_get_all_transfers_selects_requested_client(app, client, transfers):
    other = Mock(spec=Boinc)
    selected = Mock(spec=Boinc)
    selected.get_file_transfers.return_value = {"file_transfers": transfers}
    app.config["clients"] = {
        "1": {"instance": other},
        "2": {"instance": selected},
    }

    resp = client.get("/v1/transfers/all?client=2")

    assert resp.status_code == 200
    assert resp.json == {"file_transfers": transfers}
    selected.get_file_transfers.assert_called_once_with()
    other.get_file_transfers.assert_not_called()


def test_get_all_transfers_missing_client_returns_400(client):
    assert client.get("/v1/transfers/all").status_code == 400


def test_get_all_transfers_unknown_client_returns_404(mock_client):
    assert mock_client.get("/v1/transfers/all?client=unknown").status_code == 404
