"""Generated from Smithy shape ``com.amazonaws.groundstation#DeleteEphemerisRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.uuid


class DeleteEphemerisRequest(TypedDict, closed=True):
    ephemeris_id: "capo_groundstation.types.uuid.Uuid"
    """<p>The AWS Ground Station ephemeris ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteEphemerisRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteEphemerisRequest:
    out: DeleteEphemerisRequest = {}  # type: ignore[typeddict-item]
    if data.get("ephemerisId") is not None:
        out["ephemeris_id"] = data["ephemerisId"]
    else:
        out["ephemeris_id"] = ""
    return out
