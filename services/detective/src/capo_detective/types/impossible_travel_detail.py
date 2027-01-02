"""Generated from Smithy shape ``com.amazonaws.detective#ImpossibleTravelDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.hourly_time_delta
    import capo_detective.types.ip_address
    import capo_detective.types.location


class ImpossibleTravelDetail(TypedDict, closed=True):
    starting_ip_address: NotRequired["capo_detective.types.ip_address.IpAddress"]
    """<p>IP address where the resource was first used in the impossible travel.</p>"""
    ending_ip_address: NotRequired["capo_detective.types.ip_address.IpAddress"]
    """<p>IP address where the resource was last used in the impossible travel.</p>"""
    starting_location: NotRequired["capo_detective.types.location.Location"]
    """<p>Location where the resource was first used in the impossible travel.</p>"""
    ending_location: NotRequired["capo_detective.types.location.Location"]
    """<p>Location where the resource was last used in the impossible travel.</p>"""
    hourly_time_delta: NotRequired[
        "capo_detective.types.hourly_time_delta.HourlyTimeDelta"
    ]
    """<p>Returns the time difference between the first and last timestamp the resource was used.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImpossibleTravelDetail:
    out: ImpossibleTravelDetail = {}  # type: ignore[typeddict-item]
    if data.get("StartingIpAddress") is not None:
        out["starting_ip_address"] = data["StartingIpAddress"]
    if data.get("EndingIpAddress") is not None:
        out["ending_ip_address"] = data["EndingIpAddress"]
    if data.get("StartingLocation") is not None:
        out["starting_location"] = data["StartingLocation"]
    if data.get("EndingLocation") is not None:
        out["ending_location"] = data["EndingLocation"]
    if data.get("HourlyTimeDelta") is not None:
        out["hourly_time_delta"] = data["HourlyTimeDelta"]
    return out
