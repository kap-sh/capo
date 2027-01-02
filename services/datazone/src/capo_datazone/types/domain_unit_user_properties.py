"""Generated from Smithy shape ``com.amazonaws.datazone#DomainUnitUserProperties``."""

from typing_extensions import NotRequired, TypedDict


class DomainUnitUserProperties(TypedDict, closed=True):
    user_id: NotRequired["str"]
    """<p>The ID of teh domain unit user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DomainUnitUserProperties:
    out: DomainUnitUserProperties = {}  # type: ignore[typeddict-item]
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    return out
