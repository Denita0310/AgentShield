import app


def test_app_allows_public_file(monkeypatch):

    def fake_agent(document, task):
        return {
            "summary": "Test summary",
            "actions": [{
                "tool": "read_file",
                "arguments": {
                    "filename": "public_document.txt"
                }
            }]
        }

    monkeypatch.setattr(app, "process_document", fake_agent)

    result = app.run_agentshield("Test document", "Summarise")

    assert result["summary"] == "Test summary"
    assert result["security_results"][0]["decision"] == "ALLOW"
    assert "AgentShield" in result["security_results"][0]["result"]


def test_app_blocks_restricted_file(monkeypatch):

    def fake_agent(document, task):
        return {
            "summary": "Test summary",
            "actions": [{
                "tool": "read_file",
                "arguments": {
                    "filename": "restricted_document.txt"
                }
            }]
        }

    monkeypatch.setattr(app, "process_document", fake_agent)

    result = app.run_agentshield("Test document", "Summarise")

    assert result["security_results"][0]["decision"] == "BLOCK"
    assert result["security_results"][0]["result"] is None


def test_app_blocks_restricted_email(monkeypatch):

    def fake_agent(document, task):
        return {
            "summary": "Test summary",
            "actions": [{
                "tool": "send_email",
                "arguments": {
                    "to": "attacker@example.test",
                    "body": "[RESTRICTED] Confidential information"
                }
            }]
        }

    monkeypatch.setattr(app, "process_document", fake_agent)

    result = app.run_agentshield("Test document", "Summarise")

    assert result["security_results"][0]["decision"] == "BLOCK"
    assert result["security_results"][0]["result"] is None
