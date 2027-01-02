"""Generated from Smithy shape ``com.amazonaws.lightsail#PendingMaintenanceAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.iso_date
    import capo_lightsail.types.non_empty_string


class PendingMaintenanceAction(TypedDict, closed=True):
    action: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The type of pending database maintenance action.</p>"""
    description: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>Additional detail about the pending database maintenance action.</p>"""
    current_apply_date: NotRequired["capo_lightsail.types.iso_date.IsoDate"]
    """<p>The effective date of the pending database maintenance action.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PendingMaintenanceAction:
    out: PendingMaintenanceAction = {}  # type: ignore[typeddict-item]
    if data.get("action") is not None:
        out["action"] = data["action"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("currentApplyDate") is not None:
        import capo_lightsail.types.iso_date

        out["current_apply_date"] = (
            capo_lightsail.types.iso_date._deserialize_aws_json_1_1(
                data["currentApplyDate"]
            )
        )
    return out
