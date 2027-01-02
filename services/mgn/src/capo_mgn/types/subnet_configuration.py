"""Generated from Smithy shape ``com.amazonaws.mgn#SubnetConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.availability_zone_id


class SubnetConfiguration(TypedDict, closed=True):
    availability_zone_id: NotRequired[
        "capo_mgn.types.availability_zone_id.AvailabilityZoneID"
    ]
    """<p>The ID of the subnet's Availability Zone.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SubnetConfiguration:
    out: SubnetConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("availabilityZoneID") is not None:
        out["availability_zone_id"] = data["availabilityZoneID"]
    return out
