"""Generated from Smithy shape ``com.amazonaws.amp#AlertManagerDefinitionStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amp.types.alert_manager_definition_status_code


class AlertManagerDefinitionStatus(TypedDict, closed=True):
    status_code: "capo_amp.types.alert_manager_definition_status_code.AlertManagerDefinitionStatusCode"
    """<p>The current status of the alert manager. </p>"""
    status_reason: NotRequired["str"]
    """<p>If there is a failure, the reason for the failure.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AlertManagerDefinitionStatus:
    out: AlertManagerDefinitionStatus = {}  # type: ignore[typeddict-item]
    if data.get("statusCode") is not None:
        out["status_code"] = data["statusCode"]
    else:
        out["status_code"] = ""
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    return out
