"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#BatchUpdateDetectorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.update_detector_requests


class BatchUpdateDetectorRequest(TypedDict, closed=True):
    detectors: (
        "capo_iot_events_data.types.update_detector_requests.UpdateDetectorRequests"
    )
    """<p>The list of detectors (instances) to update, along with the values to update.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchUpdateDetectorRequest) -> dict:
    out: dict = {}
    import capo_iot_events_data.types.update_detector_requests

    out["detectors"] = (
        capo_iot_events_data.types.update_detector_requests._serialize_json(
            value["detectors"]
        )
    )
    return out
