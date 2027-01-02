"""Generated from Smithy shape ``com.amazonaws.drs#DeleteRecoveryInstanceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_drs.types.recovery_instance_id


class DeleteRecoveryInstanceRequest(TypedDict, closed=True):
    recovery_instance_id: "capo_drs.types.recovery_instance_id.RecoveryInstanceID"
    """<p>The ID of the Recovery Instance to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteRecoveryInstanceRequest) -> dict:
    out: dict = {}
    out["recoveryInstanceID"] = value["recovery_instance_id"]
    return out
