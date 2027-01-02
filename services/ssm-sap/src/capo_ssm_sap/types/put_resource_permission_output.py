"""Generated from Smithy shape ``com.amazonaws.ssmsap#PutResourcePermissionOutput``."""

from typing_extensions import NotRequired, TypedDict


class PutResourcePermissionOutput(TypedDict, closed=True):
    policy: NotRequired["str"]
    """<p/>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutResourcePermissionOutput:
    out: PutResourcePermissionOutput = {}  # type: ignore[typeddict-item]
    if data.get("Policy") is not None:
        out["policy"] = data["Policy"]
    return out
