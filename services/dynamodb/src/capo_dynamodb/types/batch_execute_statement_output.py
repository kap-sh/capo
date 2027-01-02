"""Generated from Smithy shape ``com.amazonaws.dynamodb#BatchExecuteStatementOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.consumed_capacity_multiple
    import capo_dynamodb.types.parti_ql_batch_response


class BatchExecuteStatementOutput(TypedDict, closed=True):
    responses: NotRequired[
        "capo_dynamodb.types.parti_ql_batch_response.PartiQLBatchResponse"
    ]
    """<p>The response to each PartiQL statement in the batch. The values of the list are ordered according to the ordering of the request statements.</p>"""
    consumed_capacity: NotRequired[
        "capo_dynamodb.types.consumed_capacity_multiple.ConsumedCapacityMultiple"
    ]
    """<p>The capacity units consumed by the entire operation. The values of the list are ordered according to the ordering of the statements.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchExecuteStatementOutput:
    out: BatchExecuteStatementOutput = {}  # type: ignore[typeddict-item]
    if data.get("Responses") is not None:
        import capo_dynamodb.types.parti_ql_batch_response

        out["responses"] = (
            capo_dynamodb.types.parti_ql_batch_response._deserialize_aws_json_1_0(
                data["Responses"]
            )
        )
    if data.get("ConsumedCapacity") is not None:
        import capo_dynamodb.types.consumed_capacity_multiple

        out["consumed_capacity"] = (
            capo_dynamodb.types.consumed_capacity_multiple._deserialize_aws_json_1_0(
                data["ConsumedCapacity"]
            )
        )
    return out
