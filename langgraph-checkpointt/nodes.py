def input_node(state):
    print(f"\nUser Input: {state['user_input']}")
    return state


def validation_node(state):
    print("\nValidating input...")

    if len(state["user_input"]) >= 5:
        state["valid"] = True
        print("Validation Passed")
    else:
        state["valid"] = False
        print("Validation Failed")

    return state


def retry_node(state):
    state["retries"] += 1

    print(f"\nRetry Attempt #{state['retries']}")

    state["user_input"] = input(
        "Please enter a longer input (5+ chars): "
    )

    return state


def human_review_node(state):
    print("\nHuman Review Checkpoint")

    approval = input(
        "Approve workflow? (yes/no): "
    ).strip().lower()

    state["approved"] = approval

    return state


def response_node(state):

    state["response"] = (
        f"Workflow completed successfully "
        f"for input: {state['user_input']}"
    )

    print(state["response"])

    return state