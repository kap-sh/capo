"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#BatchDeleteDetectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.batch_delete_detector_error_entries


class BatchDeleteDetectorResponse(TypedDict, closed=True):
    batch_delete_detector_error_entries: NotRequired[
        "capo_iot_events_data.types.batch_delete_detector_error_entries.BatchDeleteDetectorErrorEntries"
    ]
    """<p>A list of errors associated with the request, or an empty array (<code>[]</code>) if there are no errors. Each error entry contains a <code>messageId</code> that helps you identify the entry that failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchDeleteDetectorResponse:
    out: BatchDeleteDetectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("batchDeleteDetectorErrorEntries") is not None:
        import capo_iot_events_data.types.batch_delete_detector_error_entries

        out["batch_delete_detector_error_entries"] = (
            capo_iot_events_data.types.batch_delete_detector_error_entries._deserialize_json(
                data["batchDeleteDetectorErrorEntries"]
            )
        )
    return out
