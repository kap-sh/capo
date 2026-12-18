"""Generated from Smithy shape ``com.amazonaws.groundstation#DeleteMissionProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.uuid


class DeleteMissionProfileRequest(TypedDict, closed=True):
    mission_profile_id: "capo_groundstation.types.uuid.Uuid"
    """<p>UUID of a mission profile.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteMissionProfileRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteMissionProfileRequest:
    out: DeleteMissionProfileRequest = {}  # type: ignore[typeddict-item]
    if data.get("missionProfileId") is not None:
        out["mission_profile_id"] = data["missionProfileId"]
    else:
        out["mission_profile_id"] = ""
    return out
