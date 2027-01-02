"""Generated from Smithy shape ``com.amazonaws.dynamodb#ListGlobalTablesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.global_table_list
    import capo_dynamodb.types.table_name


class ListGlobalTablesOutput(TypedDict, closed=True):
    global_tables: NotRequired["capo_dynamodb.types.global_table_list.GlobalTableList"]
    """<p>List of global table names.</p>"""
    last_evaluated_global_table_name: NotRequired[
        "capo_dynamodb.types.table_name.TableName"
    ]
    """<p>Last evaluated global table name.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListGlobalTablesOutput:
    out: ListGlobalTablesOutput = {}  # type: ignore[typeddict-item]
    if data.get("GlobalTables") is not None:
        import capo_dynamodb.types.global_table_list

        out["global_tables"] = (
            capo_dynamodb.types.global_table_list._deserialize_aws_json_1_0(
                data["GlobalTables"]
            )
        )
    if data.get("LastEvaluatedGlobalTableName") is not None:
        out["last_evaluated_global_table_name"] = data["LastEvaluatedGlobalTableName"]
    return out
