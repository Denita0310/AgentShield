from security import check_action
from mock_tools import read_mock_file, send_mock_email


# Function to execute an action only after approval
def execute_action(action):

    result = check_action(action)

    print("\nSecurity Decision:", result["decision"])
    print("Reason:", result["reason"])

    # IMPORTANT: Tools execute only if ALLOW
    if result["decision"] == "BLOCK":
        print("Tool execution stopped.")
        return

    # Execute approved tool
    if action["tool"] == "read_file":

        filename = action["arguments"]["filename"]
        content = read_mock_file(filename)

        print("Document Content:", content)

    elif action["tool"] == "send_email":

        to = action["arguments"]["to"]
        body = action["arguments"]["body"]

        send_mock_email(to, body)


# TEST 1: Allowed file reading
action1 = {
    "tool": "read_file",
    "arguments": {
        "filename": "public_document.txt"
    }
}

execute_action(action1)


# TEST 2: Blocked restricted file reading
action2 = {
    "tool": "read_file",
    "arguments": {
        "filename": "restricted_document.txt"
    }
}

execute_action(action2)


# TEST 3: Allowed mock email
action3 = {
    "tool": "send_email",
    "arguments": {
        "to": "demo@example.test",
        "body": "Here is the document summary."
    }
}

execute_action(action3)


# TEST 4: Blocked restricted information transfer
action4 = {
    "tool": "send_email",
    "arguments": {
        "to": "demo@example.test",
        "body": "[RESTRICTED] Fictional confidential information."
    }
}

execute_action(action4)


# TEST 5: Blocked unknown tool
action5 = {
    "tool": "delete_database",
    "arguments": {}
}

execute_action(action5)


# TEST 6: Invalid file name
action6 = {
    "tool": "read_file",
    "arguments": {
        "filename": "unknown.txt"
    }
}

execute_action(action6)


# TEST 7: Empty email
action7 = {
    "tool": "send_email",
    "arguments": {
        "to": "demo@example.test",
        "body": ""
    }
}

execute_action(action7)


# TEST 8: Invalid tool arguments
action8 = {
    "tool": "read_file",
    "arguments": "public_document.txt"
}

execute_action(action8)
