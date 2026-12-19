"""Tests for the database_handler module."""

from unittest.mock import MagicMock, patch
import database_handler
import datetime as dt
import space_trader_classes
import pytest

SPACE_RESET1 = space_trader_classes.SpaceReset(
    1, dt.datetime(2026, 11, 1), dt.datetime(2026, 11, 8, 13), "v2.3.0"
)
SPACE_RESET2 = space_trader_classes.SpaceReset(
    2, "2026-12-01 00:00:00+00", "2026-12-08 13:00:00+00", "v2.3.0"
)


@pytest.mark.parametrize(
    "error, func_input, correct_return, expect_insert",
    [
        (None, {"spacereset": SPACE_RESET2}, SPACE_RESET2, True),
        (
            None,
            {
                "spacereset": space_trader_classes.SpaceReset(
                    None, "2026-11-01", "2026-11-08", "v2.3.0"
                )
            },
            SPACE_RESET1,
            False,
        ),
        (SyntaxError(), {"spacereset": SPACE_RESET2}, None, True),
    ],
    ids=["correct", "already_inserted", "API ERROR"],
)
@patch("database_handler.current_reset")
@patch("database_handler.engine")
def test_insert_Spacereset(
    engine: MagicMock,
    cur_rest_mock: MagicMock,
    error: Exception,
    func_input: dict,
    correct_return,
    expect_insert,
):
    """Tests the insert_spacereset function.

    Args:
        engine (MagicMock): Mocked database engine.
        cur_rest_mock (MagicMock): Mocked current_reset function.
        error (Exception): Error raised as side_effect when the insert is executed.
        func_input (dict): Arguments passed to the tested function.
        correct_return (space_trader_classes.SpaceReset | None): Expected return value.
        expect_insert (bool): Whether an insert into the database is expected.
    """
    # configure the mocks
    cur_rest_mock.side_effect = [SPACE_RESET1, SPACE_RESET2]
    mock_connection = engine.connect.return_value
    if error is not None:
        mock_connection.execute.side_effect = error

    # call the tested function
    res = database_handler.insert_spacereset(**func_input)

    # check the return value
    if correct_return is None:
        assert res is None
    else:
        assert vars(res) == vars(correct_return)

    # If the reset already exists, the function must not open a connection,
    # so the remaining asserts do not apply.
    if not expect_insert:
        engine.connect.assert_not_called()
        return

    engine.connect.assert_called_once()
    mock_connection.execute.assert_called_once()

    query, params = mock_connection.execute.call_args.args
    assert "INSERT INTO spacereset" in str(query)
    assert params == {
        "start_time": func_input["spacereset"].started_at,
        "end_time": func_input["spacereset"].ended_at,
        "api_version": func_input["spacereset"].api_version,
    }
    mock_connection.close.assert_called_once()
    if error is None:
        mock_connection.commit.assert_called_once()
    else:
        mock_connection.commit.assert_not_called()
