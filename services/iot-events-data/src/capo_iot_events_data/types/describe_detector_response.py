"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#DescribeDetectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.detector


class DescribeDetectorResponse(TypedDict, closed=True):
    detector: NotRequired["capo_iot_events_data.types.detector.Detector"]
    """<p>Information about the detector (instance).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDetectorResponse:
    out: DescribeDetectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("detector") is not None:
        import capo_iot_events_data.types.detector

        out["detector"] = capo_iot_events_data.types.detector._deserialize_json(
            data["detector"]
        )
    return out
