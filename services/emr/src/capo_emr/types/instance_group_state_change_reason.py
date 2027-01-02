"""Generated from Smithy shape ``com.amazonaws.emr#InstanceGroupStateChangeReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.instance_group_state_change_reason_code
    import capo_emr.types.string


class InstanceGroupStateChangeReason(TypedDict, closed=True):
    code: NotRequired[
        "capo_emr.types.instance_group_state_change_reason_code.InstanceGroupStateChangeReasonCode"
    ]
    """<p>The programmable code for the state change reason.</p>"""
    message: NotRequired["capo_emr.types.string.String"]
    """<p>The status change reason description.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceGroupStateChangeReason:
    out: InstanceGroupStateChangeReason = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_emr.types.instance_group_state_change_reason_code

        out["code"] = (
            capo_emr.types.instance_group_state_change_reason_code._deserialize_aws_json_1_1(
                data["Code"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
