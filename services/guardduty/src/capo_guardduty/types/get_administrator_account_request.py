"""Generated from Smithy shape ``com.amazonaws.guardduty#GetAdministratorAccountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.detector_id


class GetAdministratorAccountRequest(TypedDict, closed=True):
    detector_id: "capo_guardduty.types.detector_id.DetectorId"
    """<p>The unique ID of the detector of the GuardDuty member account.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAdministratorAccountRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAdministratorAccountRequest:
    out: GetAdministratorAccountRequest = {}  # type: ignore[typeddict-item]
    if data.get("DetectorId") is not None:
        out["detector_id"] = data["DetectorId"]
    else:
        out["detector_id"] = ""
    return out
