"""Generated from Smithy shape ``com.amazonaws.autoscaling#BatchPutScheduledUpdateGroupActionType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.scheduled_update_group_action_requests
    import capo_auto_scaling.types.xml_string_max_len255


class BatchPutScheduledUpdateGroupActionType(TypedDict, closed=True):
    auto_scaling_group_name: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len255.XmlStringMaxLen255"
    ]
    """<p>The name of the Auto Scaling group.</p>"""
    scheduled_update_group_actions: NotRequired[
        "capo_auto_scaling.types.scheduled_update_group_action_requests.ScheduledUpdateGroupActionRequests"
    ]
    """<p>One or more scheduled actions. The maximum number allowed is 50.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: BatchPutScheduledUpdateGroupActionType,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "auto_scaling_group_name" in value:
        pairs.append(
            (f"{key_prefix}AutoScalingGroupName", str(value["auto_scaling_group_name"]))
        )
    if "scheduled_update_group_actions" in value:
        import capo_auto_scaling.types.scheduled_update_group_action_requests

        capo_auto_scaling.types.scheduled_update_group_action_requests._serialize_query(
            value["scheduled_update_group_actions"],
            pairs,
            f"{key_prefix}ScheduledUpdateGroupActions",
        )
