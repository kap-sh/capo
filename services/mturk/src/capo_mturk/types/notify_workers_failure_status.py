"""Generated from Smithy shape ``com.amazonaws.mturk#NotifyWorkersFailureStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.customer_id
    import capo_mturk.types.notify_workers_failure_code
    import capo_mturk.types.string


class NotifyWorkersFailureStatus(TypedDict, closed=True):
    notify_workers_failure_code: NotRequired[
        "capo_mturk.types.notify_workers_failure_code.NotifyWorkersFailureCode"
    ]
    """<p> Encoded value for the failure type. </p>"""
    notify_workers_failure_message: NotRequired["capo_mturk.types.string.String"]
    """<p> A message detailing the reason the Worker could not be notified. </p>"""
    worker_id: NotRequired["capo_mturk.types.customer_id.CustomerId"]
    """<p> The ID of the Worker.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> NotifyWorkersFailureStatus:
    out: NotifyWorkersFailureStatus = {}  # type: ignore[typeddict-item]
    if data.get("NotifyWorkersFailureCode") is not None:
        import capo_mturk.types.notify_workers_failure_code

        out["notify_workers_failure_code"] = (
            capo_mturk.types.notify_workers_failure_code._deserialize_aws_json_1_1(
                data["NotifyWorkersFailureCode"]
            )
        )
    if data.get("NotifyWorkersFailureMessage") is not None:
        out["notify_workers_failure_message"] = data["NotifyWorkersFailureMessage"]
    if data.get("WorkerId") is not None:
        out["worker_id"] = data["WorkerId"]
    return out
