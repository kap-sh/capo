"""Generated from Smithy shape ``com.amazonaws.connect#InstanceStatusReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.string


class InstanceStatusReason(TypedDict, closed=True):
    message: NotRequired["capo_connect.types.string.String"]
    """<p>The message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InstanceStatusReason:
    out: InstanceStatusReason = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
