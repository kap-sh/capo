"""Generated from Smithy shape ``com.amazonaws.datazone#OwnerGroupPropertiesOutput``."""

from typing_extensions import NotRequired, TypedDict


class OwnerGroupPropertiesOutput(TypedDict, closed=True):
    group_id: NotRequired["str"]
    """<p>The ID of the domain unit owners group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OwnerGroupPropertiesOutput:
    out: OwnerGroupPropertiesOutput = {}  # type: ignore[typeddict-item]
    if data.get("groupId") is not None:
        out["group_id"] = data["groupId"]
    return out
