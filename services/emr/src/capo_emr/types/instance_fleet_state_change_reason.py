"""Generated from Smithy shape ``com.amazonaws.emr#InstanceFleetStateChangeReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.instance_fleet_state_change_reason_code
    import capo_emr.types.string


class InstanceFleetStateChangeReason(TypedDict, closed=True):
    code: NotRequired[
        "capo_emr.types.instance_fleet_state_change_reason_code.InstanceFleetStateChangeReasonCode"
    ]
    """<p>A code corresponding to the reason the state change occurred.</p>"""
    message: NotRequired["capo_emr.types.string.String"]
    """<p>An explanatory message.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceFleetStateChangeReason:
    out: InstanceFleetStateChangeReason = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_emr.types.instance_fleet_state_change_reason_code

        out["code"] = (
            capo_emr.types.instance_fleet_state_change_reason_code._deserialize_aws_json_1_1(
                data["Code"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
