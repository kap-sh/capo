"""Generated from Smithy shape ``com.amazonaws.dynamodb#BatchStatementResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.attribute_map
    import capo_dynamodb.types.batch_statement_error
    import capo_dynamodb.types.table_name


class BatchStatementResponse(TypedDict, closed=True):
    error: NotRequired["capo_dynamodb.types.batch_statement_error.BatchStatementError"]
    """<p> The error associated with a failed PartiQL batch statement. </p>"""
    table_name: NotRequired["capo_dynamodb.types.table_name.TableName"]
    """<p> The table name associated with a failed PartiQL batch statement. </p>"""
    item: NotRequired["capo_dynamodb.types.attribute_map.AttributeMap"]
    """<p> A DynamoDB item associated with a BatchStatementResponse </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchStatementResponse:
    out: BatchStatementResponse = {}  # type: ignore[typeddict-item]
    if data.get("Error") is not None:
        import capo_dynamodb.types.batch_statement_error

        out["error"] = (
            capo_dynamodb.types.batch_statement_error._deserialize_aws_json_1_0(
                data["Error"]
            )
        )
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("Item") is not None:
        import capo_dynamodb.types.attribute_map

        out["item"] = capo_dynamodb.types.attribute_map._deserialize_aws_json_1_0(
            data["Item"]
        )
    return out
