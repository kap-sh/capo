"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#TaskProcessingDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.target


class TaskProcessingDetails(TypedDict, closed=True):
    number_of_canceled_things: NotRequired["int"]
    """<p>The number of canceled things in an over-the-air (OTA) task.</p>"""
    number_of_failed_things: NotRequired["int"]
    """<p>The number of failed things in an over-the-air (OTA) task.</p>"""
    number_of_in_progress_things: NotRequired["int"]
    """<p>The number of in progress things in an over-the-air (OTA) task.</p>"""
    number_of_queued_things: NotRequired["int"]
    """<p>The number of queued things in an over-the-air (OTA) task.</p>"""
    number_of_rejected_things: NotRequired["int"]
    """<p>The number of rejected things in an over-the-air (OTA) task.</p>"""
    number_of_removed_things: NotRequired["int"]
    """<p>The number of removed things in an over-the-air (OTA) task.</p>"""
    number_of_succeeded_things: NotRequired["int"]
    """<p>The number of succeeded things in an over-the-air (OTA) task.</p>"""
    number_of_timed_out_things: NotRequired["int"]
    """<p>The number of timed out things in an over-the-air (OTA) task.</p>"""
    processing_targets: NotRequired["capo_iot_managed_integrations.types.target.Target"]
    """<p>The targets of the over-the-air (OTA) task.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TaskProcessingDetails:
    out: TaskProcessingDetails = {}  # type: ignore[typeddict-item]
    if data.get("NumberOfCanceledThings") is not None:
        out["number_of_canceled_things"] = data["NumberOfCanceledThings"]
    if data.get("NumberOfFailedThings") is not None:
        out["number_of_failed_things"] = data["NumberOfFailedThings"]
    if data.get("NumberOfInProgressThings") is not None:
        out["number_of_in_progress_things"] = data["NumberOfInProgressThings"]
    if data.get("numberOfQueuedThings") is not None:
        out["number_of_queued_things"] = data["numberOfQueuedThings"]
    if data.get("numberOfRejectedThings") is not None:
        out["number_of_rejected_things"] = data["numberOfRejectedThings"]
    if data.get("numberOfRemovedThings") is not None:
        out["number_of_removed_things"] = data["numberOfRemovedThings"]
    if data.get("numberOfSucceededThings") is not None:
        out["number_of_succeeded_things"] = data["numberOfSucceededThings"]
    if data.get("numberOfTimedOutThings") is not None:
        out["number_of_timed_out_things"] = data["numberOfTimedOutThings"]
    if data.get("processingTargets") is not None:
        import capo_iot_managed_integrations.types.target

        out["processing_targets"] = (
            capo_iot_managed_integrations.types.target._deserialize_json(
                data["processingTargets"]
            )
        )
    return out
