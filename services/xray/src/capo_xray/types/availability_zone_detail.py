"""Generated from Smithy shape ``com.amazonaws.xray#AvailabilityZoneDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.string


class AvailabilityZoneDetail(TypedDict, closed=True):
    name: NotRequired["capo_xray.types.string.String"]
    """<p>The name of a corresponding Availability Zone.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AvailabilityZoneDetail:
    out: AvailabilityZoneDetail = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
