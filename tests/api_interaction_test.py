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

# define sample responses of the API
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
API_RESET = {'status': 'SpaceTraders is currently online and available to play', 'version': 'v2.3.0', 'resetDate': '2026-12-06', 'description': 'SpaceTraders is a headless API and fleet-management game where players can work together or against each other to trade, explore, expand, and conquer in a dynamic and growing universe. Build your own UI, write automated scripts, or just play the game from the comfort of your terminal. The game is currently in alpha and is under active development.', 'stats': {'agents': 241, 'ships': 28621, 'systems': 7020, 'waypoints': 202020, 'accounts': 11364}, 'health': {'lastMarketUpdate': '2026-12-09T20:06:11.125Z'}, 'leaderboards': {'mostCredits': [{'agentSymbol': 'UWOT', 'credits': 2115743864}, {'agentSymbol': 'GOBBLICIDE', 'credits': 1428181318}, {'agentSymbol': 'BLOODWATTLE', 'credits': 1023090334}, {'agentSymbol': 'TIPTAP', 'credits': 965651719}, {'agentSymbol': 'WHATER', 'credits': 707512348}, {'agentSymbol': 'A73', 'credits': 647423614}, {'agentSymbol': 'TANDEM', 'credits': 528767151}, {'agentSymbol': 'VEPRINE-E', 'credits': 508420067}, {'agentSymbol': 'JEANLUC', 'credits': 487018111}, {'agentSymbol': 'FIRST-AGENT', 'credits': 454970662}, {'agentSymbol': 'HERMES-BRAVO', 'credits': 109408231}, {'agentSymbol': 'STEVE-4NQY', 'credits': 107109788}, {'agentSymbol': 'ODI', 'credits': 62322022}, {'agentSymbol': 'ALIEN-1', 'credits': 59556248}, {'agentSymbol': 'LITTLE_WEIRDO', 'credits': 59472364}], 'mostSubmittedCharts': [{'agentSymbol': 'FIRST-AGENT', 'chartCount': 27232}, {'agentSymbol': 'UWOT', 'chartCount': 15090}, {'agentSymbol': 'JEANLUC', 'chartCount': 14025}, {'agentSymbol': 'LITTLE_WEIRDO', 'chartCount': 11679}, {'agentSymbol': 'A73', 'chartCount': 11580}]}, 'serverResets': {'next': '2026-12-13T13:00:00.000Z', 'frequency': 'weekly'}, 'announcements': [{'title': 'Server Resets', 'body': 'We will be doing complete server resets frequently during the alpha to deploy fixes, add new features, and balance the game. Resets will typically be conducted on Saturday mornings. Previous access tokens will no longer be valid after the reset and you will need to re-register your agent. Take this as an opportunity to try and make it to the top of the leaderboards!'}, {'title': 'Support Us', 'body': 'Supporters of SpaceTraders can reserve their agent call sign between resets. Consider donating to support our development: https://https://my.spacetraders.io'}, {'title': 'Discord', 'body': "Our Discord community is very active and helpful. Share what you're working on, ask questions, and get help from other players and the developers: https://discord.com/invite/jh6zurdWk5"}], 'links': [{'name': 'Website', 'url': 'https://spacetraders.io'}, {'name': 'Documentation', 'url': 'https://spacetraders.io'}, {'name': 'Playground', 'url': 'https://spacetraders.io/playground'}, {'name': 'API Reference', 'url': 'https://spacetraders.io/openapi'}, {'name': 'OpenAPI Spec - Bundled', 'url': 'https://api.spacetraders.io/v2//documentation/json'}, {'name': 'Discord', 'url': 'https://discord.com/invite/jh6zurdWk5'}, {'name': 'Support Us', 'url': 'https://my.spacetraders.io'}, {'name': 'Report Issues', 'url': 'https://github.com/SpaceTradersAPI/api-docs/issues'}, {'name': 'Wiki', 'url': 'https://github.com/SpaceTradersAPI/api-docs/wiki'}, {'name': 'Account Portal', 'url': 'https://my.spacetraders.io'}, {'name': 'Twitter', 'url': 'https://twitter.com/SpaceTradersAPI'}]}

# defines the test cases of the fowlings test function (uses parameters)
@pytest.mark.parametrize(
    "response, correct_response_type, correct_response_value",
    [
        (API_AGENT, space_trader_classes.Agent, space_trader_classes.Agent(1, "test1","testtoken", "COSMIC", "X1-FGC2")),
        (ApiError(500, "test1"),  type(None), None),
    ],
    ids=["correct", "API ERROR"],
)

#mocks the the functions call of the tested function
@patch("database_handler.current_reset")
@patch("api_interaction.api_request")

#defines test function
def test_create_agent(mock_api, mock_db, response, correct_response_type, correct_response_value):
    """tests the create Agent function of the API

    Args:
        mock_api (_type_): the mocked API interface
        mock_db (_type_): mocked Database interface
        response (_type_): orginal response of the API
        correct_response_type (_type_): the correct type
        correct_response_value (_type_): the corrct value
    """
    # Get type of API Response (Exception?) and configures mocks
    if isinstance(response, Exception):
        mock_api.side_effect = response
    else:
        mock_api.return_value = response

    mock_db.return_value = space_trader_classes.SpaceReset(1, "2026-11-01 00:00:00+00", "2026-11-08 13:00:00+00", "v2.3.0")

    # Calls the tested function
    res = api_interaction.create_agent("test1", "asdasdas")

    # check results of the test
    assert isinstance(res, correct_response_type)
    if correct_response_value is None:
        assert res is None
    else:
        assert vars(res) == vars(correct_response_value)

@pytest.mark.parametrize(
    "response, correct_response_type, correct_response_value",
    [
        (API_RESET, space_trader_classes.SpaceReset, space_trader_classes.SpaceReset(None, '2026-12-06','2026-12-13T13:00:00.000Z', 'v2.3.0')),
        (ApiError(500, "test1"),  type(None), None),
    ],
    ids=["correct", "API ERROR"],
)

@patch("api_interaction.api_request")
def test_get_reset_info(mock_api, response, correct_response_type, correct_response_value):
    """function to test the get reset_info function of the API

    Args:
        mock_api (_type_): mocked API interface
        response (_type_): orginal API response
        correct_response_type (_type_): the correct type
        correct_response_value (_type_): the corrct value
    """
    # Get type of API Response (Exception?) and configures mocks
    if isinstance(response, Exception):
        mock_api.side_effect = response
    else:
        mock_api.return_value = response

    # Calls the tested function
    res = api_interaction.api_get_reset_info()

    # check results of the test
    assert isinstance(res, correct_response_type)
    if correct_response_value is None:
        assert res is None
    else:
        assert vars(res) == vars(correct_response_value)
