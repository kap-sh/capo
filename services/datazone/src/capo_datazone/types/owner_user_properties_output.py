"""Generated from Smithy shape ``com.amazonaws.datazone#OwnerUserPropertiesOutput``."""

from typing_extensions import NotRequired, TypedDict


class OwnerUserPropertiesOutput(TypedDict, closed=True):
    user_id: NotRequired["str"]
    """<p>The ID of the owner user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OwnerUserPropertiesOutput:
    out: OwnerUserPropertiesOutput = {}  # type: ignore[typeddict-item]
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    return out
