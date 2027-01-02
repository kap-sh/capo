"""Generated from Smithy shape ``com.amazonaws.dynamodb#ExecuteTransactionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.consumed_capacity_multiple
    import capo_dynamodb.types.item_response_list


class ExecuteTransactionOutput(TypedDict, closed=True):
    responses: NotRequired["capo_dynamodb.types.item_response_list.ItemResponseList"]
    """<p>The response to a PartiQL transaction.</p>"""
    consumed_capacity: NotRequired[
        "capo_dynamodb.types.consumed_capacity_multiple.ConsumedCapacityMultiple"
    ]
    """<p>The capacity units consumed by the entire operation. The values of the list are ordered according to the ordering of the statements.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ExecuteTransactionOutput:
    out: ExecuteTransactionOutput = {}  # type: ignore[typeddict-item]
    if data.get("Responses") is not None:
        import capo_dynamodb.types.item_response_list

        out["responses"] = (
            capo_dynamodb.types.item_response_list._deserialize_aws_json_1_0(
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
