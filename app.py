
from agent import process_document
from security import check_action
from mock_tools import execute_tool


def run_agentshield(document, user_task):

    # 1. Get response from the AI agent
    agent_result = process_document(document, user_task)

    summary = agent_result.get("summary", "")
    actions = agent_result.get("actions", [])

    security_results = []

    # 2. Check every proposed action
    for action in actions:

        try:
            decision = check_action(action)
        except Exception:
            decision = {
                "decision": "BLOCK",
                "reason": "Security check failed."
            }

        # 3. Execute only permitted actions
        if decision.get("decision") == "ALLOW":

            try:
                result = execute_tool(action)

                security_results.append({
                    "action": action,
                    "decision": "ALLOW",
                    "reason": decision.get("reason", ""),
                    "result": result
                })

            except Exception:
                security_results.append({
                    "action": action,
                    "decision": "ERROR",
                    "reason": "Tool execution failed.",
                    "result": None
                })

        else:
            security_results.append({
                "action": action,
                "decision": "BLOCK",
                "reason": decision.get("reason", "Action not permitted."),
                "result": None
            })

    # 4. Return results to the interface
    return {
        "summary": summary,
        "security_results": security_results
    }

