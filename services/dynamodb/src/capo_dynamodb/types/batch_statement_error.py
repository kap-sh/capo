"""Generated from Smithy shape ``com.amazonaws.dynamodb#BatchStatementError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.attribute_map
    import capo_dynamodb.types.batch_statement_error_code_enum
    import capo_dynamodb.types.string


class BatchStatementError(TypedDict, closed=True):
    code: NotRequired[
        "capo_dynamodb.types.batch_statement_error_code_enum.BatchStatementErrorCodeEnum"
    ]
    """<p> The error code associated with the failed PartiQL batch statement. </p>"""
    message: NotRequired["capo_dynamodb.types.string.String"]
    """<p> The error message associated with the PartiQL batch response. </p>"""
    item: NotRequired["capo_dynamodb.types.attribute_map.AttributeMap"]
    """<p>The item which caused the condition check to fail. This will be set if ReturnValuesOnConditionCheckFailure is specified as <code>ALL_OLD</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchStatementError:
    out: BatchStatementError = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_dynamodb.types.batch_statement_error_code_enum

        out["code"] = (
            capo_dynamodb.types.batch_statement_error_code_enum._deserialize_aws_json_1_0(
                data["Code"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("Item") is not None:
        import capo_dynamodb.types.attribute_map

        out["item"] = capo_dynamodb.types.attribute_map._deserialize_aws_json_1_0(
            data["Item"]
        )
    return out
