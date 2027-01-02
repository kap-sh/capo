"""Generated from Smithy shape ``com.amazonaws.autoscaling#BatchPutScheduledUpdateGroupActionAnswer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.failed_scheduled_update_group_action_requests


class BatchPutScheduledUpdateGroupActionAnswer(TypedDict, closed=True):
    failed_scheduled_update_group_actions: NotRequired[
        "capo_auto_scaling.types.failed_scheduled_update_group_action_requests.FailedScheduledUpdateGroupActionRequests"
    ]
    """<p>The names of the scheduled actions that could not be created or updated, including an error message.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> BatchPutScheduledUpdateGroupActionAnswer:
    out: BatchPutScheduledUpdateGroupActionAnswer = {}  # type: ignore[typeddict-item]
    child_failed_scheduled_update_group_actions = el.find(
        "FailedScheduledUpdateGroupActions"
    )
    if child_failed_scheduled_update_group_actions is not None:
        import capo_auto_scaling.types.failed_scheduled_update_group_action_requests

        out["failed_scheduled_update_group_actions"] = (
            capo_auto_scaling.types.failed_scheduled_update_group_action_requests._deserialize_query(
                child_failed_scheduled_update_group_actions
            )
        )
    return out
