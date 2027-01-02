"""Generated from Smithy shape ``com.amazonaws.ssm#PutInventoryResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.put_inventory_message


class PutInventoryResult(TypedDict, closed=True):
    message: NotRequired["capo_ssm.types.put_inventory_message.PutInventoryMessage"]
    """<p>Information about the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutInventoryResult:
    out: PutInventoryResult = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
