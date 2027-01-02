"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#DetectorSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.detector_model_name
    import capo_iot_events_data.types.detector_model_version
    import capo_iot_events_data.types.detector_state_summary
    import capo_iot_events_data.types.key_value
    import capo_iot_events_data.types.timestamp


class DetectorSummary(TypedDict, closed=True):
    detector_model_name: NotRequired[
        "capo_iot_events_data.types.detector_model_name.DetectorModelName"
    ]
    """<p>The name of the detector model that created this detector (instance).</p>"""
    key_value: NotRequired["capo_iot_events_data.types.key_value.KeyValue"]
    """<p>The value of the key (identifying the device or system) that caused the creation of this detector (instance).</p>"""
    detector_model_version: NotRequired[
        "capo_iot_events_data.types.detector_model_version.DetectorModelVersion"
    ]
    """<p>The version of the detector model that created this detector (instance).</p>"""
    state: NotRequired[
        "capo_iot_events_data.types.detector_state_summary.DetectorStateSummary"
    ]
    """<p>The current state of the detector (instance).</p>"""
    creation_time: NotRequired["capo_iot_events_data.types.timestamp.Timestamp"]
    """<p>The time the detector (instance) was created.</p>"""
    last_update_time: NotRequired["capo_iot_events_data.types.timestamp.Timestamp"]
    """<p>The time the detector (instance) was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DetectorSummary:
    out: DetectorSummary = {}  # type: ignore[typeddict-item]
    if data.get("detectorModelName") is not None:
        out["detector_model_name"] = data["detectorModelName"]
    if data.get("keyValue") is not None:
        out["key_value"] = data["keyValue"]
    if data.get("detectorModelVersion") is not None:
        out["detector_model_version"] = data["detectorModelVersion"]
    if data.get("state") is not None:
        import capo_iot_events_data.types.detector_state_summary

        out["state"] = (
            capo_iot_events_data.types.detector_state_summary._deserialize_json(
                data["state"]
            )
        )
    if data.get("creationTime") is not None:
        import capo_iot_events_data.types.timestamp

        out["creation_time"] = capo_iot_events_data.types.timestamp._deserialize_json(
            data["creationTime"]
        )
    if data.get("lastUpdateTime") is not None:
        import capo_iot_events_data.types.timestamp

        out["last_update_time"] = (
            capo_iot_events_data.types.timestamp._deserialize_json(
                data["lastUpdateTime"]
            )
        )
    return out
