"""Generated from Smithy shape ``com.amazonaws.groundstation#GroundStationData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.aws_region
    import capo_groundstation.types.ground_station_name


class GroundStationData(TypedDict, closed=True):
    ground_station_id: NotRequired[
        "capo_groundstation.types.ground_station_name.GroundStationName"
    ]
    """<p>ID of a ground station.</p>"""
    ground_station_name: NotRequired[
        "capo_groundstation.types.ground_station_name.GroundStationName"
    ]
    """<p>Name of a ground station.</p>"""
    region: NotRequired["capo_groundstation.types.aws_region.AWSRegion"]
    """<p>Ground station Region.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GroundStationData:
    out: GroundStationData = {}  # type: ignore[typeddict-item]
    if data.get("groundStationId") is not None:
        out["ground_station_id"] = data["groundStationId"]
    if data.get("groundStationName") is not None:
        out["ground_station_name"] = data["groundStationName"]
    if data.get("region") is not None:
        out["region"] = data["region"]
    return out
