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

# 2020-07-31T22:51:04.417

# "lastUpdated": "2020-07-31T22:51:04.417"
# {
#   "streams": [
#     {
#       "stream": {
#         "name": "customers",
#         "json_schema": {},
#         "supported_sync_modes": ["full_refresh"]
#       },
#       "sync_mode": "full_refresh",
#       "destination_sync_mode": "overwrite"
#     },
#     {
#       "stream": {
#         "name": "employees",
#         "json_schema": {},
#         "supported_sync_modes": ["full_refresh", "incremental"]
#       },
#       "sync_mode": "incremental",
#       "destination_sync_mode": "append"
#     }
#   ]
# }
