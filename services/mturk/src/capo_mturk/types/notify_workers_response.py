"""Generated from Smithy shape ``com.amazonaws.mturk#NotifyWorkersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.notify_workers_failure_status_list


class NotifyWorkersResponse(TypedDict, closed=True):
    notify_workers_failure_statuses: NotRequired[
        "capo_mturk.types.notify_workers_failure_status_list.NotifyWorkersFailureStatusList"
    ]
    """<p> When MTurk sends notifications to the list of Workers, it returns back any failures it encounters in this list of NotifyWorkersFailureStatus objects. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> NotifyWorkersResponse:
    out: NotifyWorkersResponse = {}  # type: ignore[typeddict-item]
    if data.get("NotifyWorkersFailureStatuses") is not None:
        import capo_mturk.types.notify_workers_failure_status_list

        out["notify_workers_failure_statuses"] = (
            capo_mturk.types.notify_workers_failure_status_list._deserialize_aws_json_1_1(
                data["NotifyWorkersFailureStatuses"]
            )
        )
    return out
