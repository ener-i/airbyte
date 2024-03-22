import os


entties = [
    "account",
    "activity",
    "allocation",
    "bill",
    "billingschedule",
    "budget",
    "class",
    "client",
    "currency",
    "customfield",
    "document",
    "employee",
    "expense",
    "expenseentry",
    "feeschedule",
    "invoice",
    "note",
    "notestatus",
    "payment",
    "assignedresource",
    "project",
    "term",
    "timeentry",
    "todo",
    "vendor",
]

found = []

for file in os.listdir(
    "/Users/grant/Desktop/experiments/airbyte/airbyte-integrations/connectors/source-bqecore/src/source_bqecore/schemas"
):
    filename = file.split(".")[0].replace("_", "")

    if filename in entties:
        found.append(filename)
        print(f"Found {filename}")
    else:
        os.remove(
            f"/Users/grant/Desktop/experiments/airbyte/airbyte-integrations/connectors/source-bqecore/src/source_bqecore/schemas/{file}"
        )

print(f"Found {len(found)} out of {len(entties)}")

for entity in entties:
    if entity not in found:
        print(f"Missing {entity}")
