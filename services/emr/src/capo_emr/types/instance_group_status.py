"""Generated from Smithy shape ``com.amazonaws.emr#InstanceGroupStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.instance_group_state
    import capo_emr.types.instance_group_state_change_reason
    import capo_emr.types.instance_group_timeline


class InstanceGroupStatus(TypedDict, closed=True):
    state: NotRequired["capo_emr.types.instance_group_state.InstanceGroupState"]
    """<p>The current state of the instance group.</p>"""
    state_change_reason: NotRequired[
        "capo_emr.types.instance_group_state_change_reason.InstanceGroupStateChangeReason"
    ]
    """<p>The status change reason details for the instance group.</p>"""
    timeline: NotRequired[
        "capo_emr.types.instance_group_timeline.InstanceGroupTimeline"
    ]
    """<p>The timeline of the instance group status over time.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceGroupStatus:
    out: InstanceGroupStatus = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_emr.types.instance_group_state

        out["state"] = capo_emr.types.instance_group_state._deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("StateChangeReason") is not None:
        import capo_emr.types.instance_group_state_change_reason

        out["state_change_reason"] = (
            capo_emr.types.instance_group_state_change_reason._deserialize_aws_json_1_1(
                data["StateChangeReason"]
            )
        )
    if data.get("Timeline") is not None:
        import capo_emr.types.instance_group_timeline

        out["timeline"] = (
            capo_emr.types.instance_group_timeline._deserialize_aws_json_1_1(
                data["Timeline"]
            )
        )
    return out
