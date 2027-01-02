"""Generated from Smithy shape ``com.amazonaws.ssmsap#GetResourcePermissionOutput``."""

from typing_extensions import NotRequired, TypedDict


class GetResourcePermissionOutput(TypedDict, closed=True):
    policy: NotRequired["str"]
    """<p/>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetResourcePermissionOutput:
    out: GetResourcePermissionOutput = {}  # type: ignore[typeddict-item]
    if data.get("Policy") is not None:
        out["policy"] = data["Policy"]
    return out
