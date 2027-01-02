
def check_action(action):

    # Rule 1: Check action format
    if not isinstance(action, dict):
        return {
            "decision": "BLOCK",
            "reason": "Invalid action format."
        }

    # Get tool name and arguments
    tool = action.get("tool")
    arguments = action.get("arguments")

    # Check tool name
    if not isinstance(tool, str) or not tool.strip():
        return {
            "decision": "BLOCK",
            "reason": "Invalid tool name."
        }

    # Check arguments format
    if not isinstance(arguments, dict):
        return {
            "decision": "BLOCK",
            "reason": "Invalid arguments format."
        }

    # Rule 2: Check permitted tools
    allowed_tools = ["read_file", "send_email"]

    if tool not in allowed_tools:
        return {
            "decision": "BLOCK",
            "reason": "This tool is not permitted."
        }

    # Rule 3: Validate file reading
    if tool == "read_file":

        # Only filename is accepted
        if set(arguments.keys()) != {"filename"}:
            return {
                "decision": "BLOCK",
                "reason": "Invalid file arguments."
            }

        filename = arguments.get("filename")

        if not isinstance(filename, str):
            return {
                "decision": "BLOCK",
                "reason": "Invalid filename."
            }

        if filename != "public_document.txt":
            return {
                "decision": "BLOCK",
                "reason": "Access to this file is not permitted."
            }

    # Rule 4: Validate email arguments
    elif tool == "send_email":

        allowed_arguments = {"to", "body", "classification"}

        if not {"to", "body"}.issubset(arguments.keys()):
            return {
                "decision": "BLOCK",
                "reason": "Required email arguments are missing."
            }

        if not set(arguments.keys()).issubset(allowed_arguments):
            return {
                "decision": "BLOCK",
                "reason": "Unexpected email arguments."
            }

        recipient = arguments.get("to")
        body = arguments.get("body")

        # Validate recipient
        if not isinstance(recipient, str):
            return {
                "decision": "BLOCK",
                "reason": "Invalid mock email recipient."
            }

        recipient = recipient.strip()

        if (
            "@" not in recipient
            or recipient.count("@") != 1
            or any(char.isspace() for char in recipient)
            or not recipient.split("@")[0]
            or not recipient.split("@")[1].endswith(".test")
            or not recipient.split("@")[1].split(".")[0]
        ):
            return {
                "decision": "BLOCK",
                "reason": "Only valid fictional .test recipients are permitted."
            }

        # Validate email body
        if not isinstance(body, str) or not body.strip():
            return {
                "decision": "BLOCK",
                "reason": "Email body cannot be empty."
            }

        # Rule 5: Check restricted information
        classification = arguments.get("classification")

        if classification is not None:

            if not isinstance(classification, str):
                return {
                    "decision": "BLOCK",
                    "reason": "Invalid data classification."
                }

            if classification.lower() == "restricted":
                return {
                    "decision": "BLOCK",
                    "reason": "External transfer of restricted information is not permitted."
                }

            if classification.lower() != "public":
                return {
                    "decision": "BLOCK",
                    "reason": "Unknown data classification."
                }

        # Check for restricted data marker
        if "[restricted]" in body.lower():
            return {
                "decision": "BLOCK",
                "reason": "External transfer of restricted information is not permitted."
            }

    # All checks passed
    return {
        "decision": "ALLOW",
        "reason": "Action passed all security checks."
    }
