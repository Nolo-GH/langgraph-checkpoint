from graph import graph

user_input = input(
    "Enter input for the workflow: "
)

result = graph.invoke(
    {
        "user_input": user_input,
        "valid": False,
        "retries": 0,
        "approved": "",
        "response": ""
    }
)

print("\nFinal State:")
print(result)
