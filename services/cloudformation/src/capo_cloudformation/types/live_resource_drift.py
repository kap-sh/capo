"""Generated from Smithy shape ``com.amazonaws.cloudformation#LiveResourceDrift``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.resource_drift_actual_value
    import capo_cloudformation.types.resource_drift_previous_value
    import capo_cloudformation.types.timestamp


class LiveResourceDrift(TypedDict, closed=True):
    previous_value: NotRequired[
        "capo_cloudformation.types.resource_drift_previous_value.ResourceDriftPreviousValue"
    ]
    """<p>The configuration value from the previous CloudFormation deployment.</p>"""
    actual_value: NotRequired[
        "capo_cloudformation.types.resource_drift_actual_value.ResourceDriftActualValue"
    ]
    """<p>The current live configuration value of the resource property.</p>"""
    drift_detection_timestamp: NotRequired[
        "capo_cloudformation.types.timestamp.Timestamp"
    ]
    """<p>The timestamp when drift was detected for this resource property.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> LiveResourceDrift:
    out: LiveResourceDrift = {}  # type: ignore[typeddict-item]
    child_previous_value = el.find("PreviousValue")
    if child_previous_value is not None:
        out["previous_value"] = str(child_previous_value.text or "")
    child_actual_value = el.find("ActualValue")
    if child_actual_value is not None:
        out["actual_value"] = str(child_actual_value.text or "")
    child_drift_detection_timestamp = el.find("DriftDetectionTimestamp")
    if child_drift_detection_timestamp is not None:
        import capo_cloudformation.types.timestamp

        out["drift_detection_timestamp"] = (
            capo_cloudformation.types.timestamp._deserialize_query(
                child_drift_detection_timestamp
            )
        )
    return out
