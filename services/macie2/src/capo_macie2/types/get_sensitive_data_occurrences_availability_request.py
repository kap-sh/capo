"""Generated from Smithy shape ``com.amazonaws.macie2#GetSensitiveDataOccurrencesAvailabilityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class GetSensitiveDataOccurrencesAvailabilityRequest(TypedDict, closed=True):
    finding_id: "capo_macie2.types.__string.__string"
    """<p>The unique identifier for the finding.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSensitiveDataOccurrencesAvailabilityRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetSensitiveDataOccurrencesAvailabilityRequest:
    out: GetSensitiveDataOccurrencesAvailabilityRequest = {}  # type: ignore[typeddict-item]
    if data.get("findingId") is not None:
        out["finding_id"] = data["findingId"]
    else:
        out["finding_id"] = ""
    return out
