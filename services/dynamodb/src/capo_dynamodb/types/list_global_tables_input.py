"""Generated from Smithy shape ``com.amazonaws.dynamodb#ListGlobalTablesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.positive_integer_object
    import capo_dynamodb.types.region_name
    import capo_dynamodb.types.table_name


class ListGlobalTablesInput(TypedDict, closed=True):
    exclusive_start_global_table_name: NotRequired[
        "capo_dynamodb.types.table_name.TableName"
    ]
    """<p>The first global table name that this operation will evaluate.</p>"""
    limit: NotRequired[
        "capo_dynamodb.types.positive_integer_object.PositiveIntegerObject"
    ]
    """<p>The maximum number of table names to return, if the parameter is not specified DynamoDB defaults to 100.</p> <p>If the number of global tables DynamoDB finds reaches this limit, it stops the operation and returns the table names collected up to that point, with a table name in the <code>LastEvaluatedGlobalTableName</code> to apply in a subsequent operation to the <code>ExclusiveStartGlobalTableName</code> parameter.</p>"""
    region_name: NotRequired["capo_dynamodb.types.region_name.RegionName"]
    """<p>Lists the global tables in a specific Region.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListGlobalTablesInput) -> dict:
    out: dict = {}
    if "exclusive_start_global_table_name" in value:
        out["ExclusiveStartGlobalTableName"] = value[
            "exclusive_start_global_table_name"
        ]
    if "limit" in value:
        out["Limit"] = value["limit"]
    if "region_name" in value:
        out["RegionName"] = value["region_name"]
    return out
