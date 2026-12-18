"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#DescribeDetectorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.detector_model_name
    import capo_iot_events_data.types.key_value


class DescribeDetectorRequest(TypedDict, closed=True):
    detector_model_name: (
        "capo_iot_events_data.types.detector_model_name.DetectorModelName"
    )
    """<p>The name of the detector model whose detectors (instances) you want information about.</p>"""
    key_value: NotRequired["capo_iot_events_data.types.key_value.KeyValue"]
    """<p>A filter used to limit results to detectors (instances) created because of the given key ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeDetectorRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeDetectorRequest:
    out: DescribeDetectorRequest = {}  # type: ignore[typeddict-item]
    if data.get("detectorModelName") is not None:
        out["detector_model_name"] = data["detectorModelName"]
    else:
        out["detector_model_name"] = ""
    if data.get("keyValue") is not None:
        out["key_value"] = data["keyValue"]
    return out
