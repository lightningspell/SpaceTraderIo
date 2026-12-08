"""
This Programm is used to test the api_interaction programm
"""

from unittest.mock import MagicMock, patch
from api_client import ApiError
import api_interaction
import space_trader_classes 
import pytest
"""
- Zu testen ist:
- Agenten erstellen und bekommen
- Waypoint bekommen -> inkl. orbitale und traits
- Systeme bekommen 
- Kurfassugn von allen Systemen bekommen
- Resets

Herausforderungen:
- API nicht direkt aufrufen sondern die Antworten mocken
- Geschwindigkeit schnell halten und dennoch alle Teilbereiche erreichen
- Datenbasis nicht verändern

"""
API_AGENT = {
                "data": {
                    "agent": {
                        "symbol": "test1",
                        "headquarters": "X1-FGC2",
                        "credits": 1,
                        "shipCount": 1 
                    },
                    "faction": {
                        "symbol":"COSMIC"
                    },
                    "accountId": "test1",
                    "token": "testtoken",
                }
            }


@pytest.mark.parametrize(
    "response, correct_response_type, correct_response_value",
    [
        (API_AGENT, space_trader_classes.Agent, space_trader_classes.Agent(1, "test1","testtoken", "COSMIC", "X1-FGC2")),
        (ApiError(500, "test1"),  type(None), None),
    ],
    ids=["correct", "API ERROR"],
)

@patch("database_handler.current_reset")
@patch("api_interaction.api_request")
def test_create_agent(mock_api, mock_db, response, correct_response_type, correct_response_value):
    
    if isinstance(response, Exception):
        mock_api.side_effect = response
    else:
        mock_api.return_value = response
    mock_db.return_value = space_trader_classes.SpaceReset(1, "2026-11-01 00:00:00+00", "2026-11-08 13:00:00+00", "v2.3.0")

    res = api_interaction.create_agent("test1", "asdasdas")

    assert isinstance(res, correct_response_type)
    if correct_response_value is None:
        assert res is None
    else:
        assert vars(res) == vars(correct_response_value)
