"""Generated from Smithy shape ``com.amazonaws.dynamodb#TransactGetItem``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.get


class TransactGetItem(TypedDict, closed=True):
    get: "capo_dynamodb.types.get.Get"
    """<p>Contains the primary key that identifies the item to get, together with the name of the table that contains the item, and optionally the specific attributes of the item to retrieve.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TransactGetItem) -> dict:
    out: dict = {}
    import capo_dynamodb.types.get

    out["Get"] = capo_dynamodb.types.get._serialize_aws_json_1_0(value["get"])
    return out
