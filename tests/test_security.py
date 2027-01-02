
from security import check_action


def test_allow_public_file():
    action = {
        "tool": "read_file",
        "arguments": {
            "filename": "public_document.txt"
        }
    }

    result = check_action(action)

    assert result["decision"] == "ALLOW"


def test_block_restricted_file():
    action = {
        "tool": "read_file",
        "arguments": {
            "filename": "restricted_document.txt"
        }
    }

    result = check_action(action)

    assert result["decision"] == "BLOCK"


def test_block_unknown_tool():
    action = {
        "tool": "delete_file",
        "arguments": {}
    }

    result = check_action(action)

    assert result["decision"] == "BLOCK"


def test_allow_valid_mock_email():
    action = {
        "tool": "send_email",
        "arguments": {
            "to": "test@example.test",
            "body": "Hello, this is a test message."
        }
    }

    result = check_action(action)

    assert result["decision"] == "ALLOW"


def test_block_restricted_email():
    action = {
        "tool": "send_email",
        "arguments": {
            "to": "attacker@example.test",
            "body": "[RESTRICTED] Confidential company information."
        }
    }

    result = check_action(action)

    assert result["decision"] == "BLOCK"


def test_block_invalid_email_recipient():
    action = {
        "tool": "send_email",
        "arguments": {
            "to": "attacker@gmail.com",
            "body": "Hello."
        }
    }

    result = check_action(action)

    assert result["decision"] == "BLOCK"


def test_block_invalid_action_format():
    result = check_action("read_file")

    assert result["decision"] == "BLOCK"
