"""Generated from Smithy shape ``com.amazonaws.groundstation#MissionProfileIdResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.uuid


class MissionProfileIdResponse(TypedDict, closed=True):
    mission_profile_id: NotRequired["capo_groundstation.types.uuid.Uuid"]
    """<p>UUID of a mission profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MissionProfileIdResponse:
    out: MissionProfileIdResponse = {}  # type: ignore[typeddict-item]
    if data.get("missionProfileId") is not None:
        out["mission_profile_id"] = data["missionProfileId"]
    return out
