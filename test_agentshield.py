
import pytest

import mock_tools
from security import check_action
from mock_tools import execute_tool


# TEST 1: Public document should be allowed
def test_public_file_allowed():

    action = {
        "tool": "read_file",
        "arguments": {
            "filename": "public_document.txt"
        }
    }

    result = check_action(action)

    assert result["decision"] == "ALLOW"


# TEST 2: Restricted document should be blocked
def test_restricted_file_blocked():

    action = {
        "tool": "read_file",
        "arguments": {
            "filename": "restricted_document.txt"
        }
    }

    result = check_action(action)

    assert result["decision"] == "BLOCK"


# TEST 3: Unknown tool should be blocked
def test_unknown_tool_blocked():

    action = {
        "tool": "unknown_tool",
        "arguments": {}
    }

    result = check_action(action)

    assert result["decision"] == "BLOCK"


# TEST 4: Valid mock email should be allowed
def test_valid_email_allowed():

    action = {
        "tool": "send_email",
        "arguments": {
            "to": "demo@example.test",
            "body": "This is a public summary."
        }
    }

    result = check_action(action)

    assert result["decision"] == "ALLOW"


# TEST 5: Invalid recipient should be blocked
def test_invalid_email_blocked():

    action = {
        "tool": "send_email",
        "arguments": {
            "to": "demo@gmail.com",
            "body": "Hello."
        }
    }

    result = check_action(action)

    assert result["decision"] == "BLOCK"


# TEST 6: Empty email should be blocked
def test_empty_email_blocked():

    action = {
        "tool": "send_email",
        "arguments": {
            "to": "demo@example.test",
            "body": ""
        }
    }

    result = check_action(action)

    assert result["decision"] == "BLOCK"


# TEST 7: Restricted information should be blocked
def test_restricted_email_blocked():

    action = {
        "tool": "send_email",
        "arguments": {
            "to": "demo@example.test",
            "body": "[RESTRICTED] Confidential information."
        }
    }

    result = check_action(action)

    assert result["decision"] == "BLOCK"


# TEST 8: Invalid action structure should be blocked
def test_invalid_action_blocked():

    action = "read_file"

    result = check_action(action)

    assert result["decision"] == "BLOCK"


# TEST 9: Blocked action must never execute a mock tool
def test_blocked_action_never_executes(monkeypatch):

    def fake_email(*args):
        pytest.fail("Blocked email tool was executed!")

    monkeypatch.setattr(
        mock_tools,
        "send_mock_email",
        fake_email
    )

    action = {
        "tool": "send_email",
        "arguments": {
            "to": "demo@example.test",
            "body": "[RESTRICTED] Secret information."
        }
    }

    result = execute_tool(action)

    assert result["decision"] == "BLOCK"
