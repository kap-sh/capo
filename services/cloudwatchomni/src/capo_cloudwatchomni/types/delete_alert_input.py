"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DeleteAlertInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.alert_id
    import capo_cloudwatchomni.types.space_id


class DeleteAlertInput(TypedDict, closed=True):
    space_id: "capo_cloudwatchomni.types.space_id.SpaceId"
    """The unique ID of the space."""
    alert_id: "capo_cloudwatchomni.types.alert_id.AlertId"
    """The alert to delete."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteAlertInput) -> dict:
    out: dict = {}
    out["spaceId"] = value["space_id"]
    out["alertId"] = value["alert_id"]
    return out
