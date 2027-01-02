"""Generated from Smithy shape ``com.amazonaws.networkmanager#Location``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string


class Location(TypedDict, closed=True):
    address: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The physical address.</p>"""
    latitude: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The latitude.</p>"""
    longitude: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The longitude.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Location) -> dict:
    out: dict = {}
    if "address" in value:
        out["Address"] = value["address"]
    if "latitude" in value:
        out["Latitude"] = value["latitude"]
    if "longitude" in value:
        out["Longitude"] = value["longitude"]
    return out


def _deserialize_json(data: dict) -> Location:
    out: Location = {}  # type: ignore[typeddict-item]
    if data.get("Address") is not None:
        out["address"] = data["Address"]
    if data.get("Latitude") is not None:
        out["latitude"] = data["Latitude"]
    if data.get("Longitude") is not None:
        out["longitude"] = data["Longitude"]
    return out
