"""Generated from Smithy shape ``com.amazonaws.datazone#DomainUnitGroupProperties``."""

from typing_extensions import NotRequired, TypedDict


class DomainUnitGroupProperties(TypedDict, closed=True):
    group_id: NotRequired["str"]
    """<p>The ID of the domain unit group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DomainUnitGroupProperties:
    out: DomainUnitGroupProperties = {}  # type: ignore[typeddict-item]
    if data.get("groupId") is not None:
        out["group_id"] = data["groupId"]
    return out
