"""Generated from Smithy shape ``com.amazonaws.connect#CreateQuickConnectResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.quick_connect_id


class CreateQuickConnectResponse(TypedDict, closed=True):
    quick_connect_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) for the quick connect. </p>"""
    quick_connect_id: NotRequired["capo_connect.types.quick_connect_id.QuickConnectId"]
    """<p>The identifier for the quick connect. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateQuickConnectResponse:
    out: CreateQuickConnectResponse = {}  # type: ignore[typeddict-item]
    if data.get("QuickConnectARN") is not None:
        out["quick_connect_arn"] = data["QuickConnectARN"]
    if data.get("QuickConnectId") is not None:
        out["quick_connect_id"] = data["QuickConnectId"]
    return out
