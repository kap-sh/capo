"""Generated from Smithy shape ``com.amazonaws.guardduty#DisassociateFromAdministratorAccountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.detector_id


class DisassociateFromAdministratorAccountRequest(TypedDict, closed=True):
    detector_id: "capo_guardduty.types.detector_id.DetectorId"
    """<p>The unique ID of the detector of the GuardDuty member account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateFromAdministratorAccountRequest) -> dict:
    out: dict = {}
    return out
