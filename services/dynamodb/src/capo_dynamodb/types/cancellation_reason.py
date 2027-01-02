"""Generated from Smithy shape ``com.amazonaws.dynamodb#CancellationReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.attribute_map
    import capo_dynamodb.types.code
    import capo_dynamodb.types.error_message


class CancellationReason(TypedDict, closed=True):
    item: NotRequired["capo_dynamodb.types.attribute_map.AttributeMap"]
    """<p>Item in the request which caused the transaction to get cancelled.</p>"""
    code: NotRequired["capo_dynamodb.types.code.Code"]
    """<p>Status code for the result of the cancelled transaction.</p>"""
    message: NotRequired["capo_dynamodb.types.error_message.ErrorMessage"]
    """<p>Cancellation reason message description.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CancellationReason:
    out: CancellationReason = {}  # type: ignore[typeddict-item]
    if data.get("Item") is not None:
        import capo_dynamodb.types.attribute_map

        out["item"] = capo_dynamodb.types.attribute_map._deserialize_aws_json_1_0(
            data["Item"]
        )
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
