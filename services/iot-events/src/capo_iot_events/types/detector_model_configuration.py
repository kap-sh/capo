"""Generated from Smithy shape ``com.amazonaws.iotevents#DetectorModelConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.amazon_resource_name
    import capo_iot_events.types.attribute_json_path
    import capo_iot_events.types.detector_model_arn
    import capo_iot_events.types.detector_model_description
    import capo_iot_events.types.detector_model_name
    import capo_iot_events.types.detector_model_version
    import capo_iot_events.types.detector_model_version_status
    import capo_iot_events.types.evaluation_method
    import capo_iot_events.types.timestamp


class DetectorModelConfiguration(TypedDict, closed=True):
    detector_model_name: NotRequired[
        "capo_iot_events.types.detector_model_name.DetectorModelName"
    ]
    """<p>The name of the detector model.</p>"""
    detector_model_version: NotRequired[
        "capo_iot_events.types.detector_model_version.DetectorModelVersion"
    ]
    """<p>The version of the detector model.</p>"""
    detector_model_description: NotRequired[
        "capo_iot_events.types.detector_model_description.DetectorModelDescription"
    ]
    """<p>A brief description of the detector model.</p>"""
    detector_model_arn: NotRequired[
        "capo_iot_events.types.detector_model_arn.DetectorModelArn"
    ]
    """<p>The ARN of the detector model.</p>"""
    role_arn: NotRequired[
        "capo_iot_events.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The ARN of the role that grants permission to AWS IoT Events to perform its operations.</p>"""
    creation_time: NotRequired["capo_iot_events.types.timestamp.Timestamp"]
    """<p>The time the detector model was created.</p>"""
    last_update_time: NotRequired["capo_iot_events.types.timestamp.Timestamp"]
    """<p>The time the detector model was last updated.</p>"""
    status: NotRequired[
        "capo_iot_events.types.detector_model_version_status.DetectorModelVersionStatus"
    ]
    """<p>The status of the detector model.</p>"""
    key: NotRequired["capo_iot_events.types.attribute_json_path.AttributeJsonPath"]
    """<p>The value used to identify a detector instance. When a device or system sends input, a new detector instance with a unique key value is created. AWS IoT Events can continue to route input to its corresponding detector instance based on this identifying information. </p> <p>This parameter uses a JSON-path expression to select the attribute-value pair in the message payload that is used for identification. To route the message to the correct detector instance, the device must send a message payload that contains the same attribute-value.</p>"""
    evaluation_method: NotRequired[
        "capo_iot_events.types.evaluation_method.EvaluationMethod"
    ]
    """<p>Information about the order in which events are evaluated and how actions are executed. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DetectorModelConfiguration:
    out: DetectorModelConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("detectorModelName") is not None:
        out["detector_model_name"] = data["detectorModelName"]
    if data.get("detectorModelVersion") is not None:
        out["detector_model_version"] = data["detectorModelVersion"]
    if data.get("detectorModelDescription") is not None:
        out["detector_model_description"] = data["detectorModelDescription"]
    if data.get("detectorModelArn") is not None:
        out["detector_model_arn"] = data["detectorModelArn"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("creationTime") is not None:
        import capo_iot_events.types.timestamp

        out["creation_time"] = capo_iot_events.types.timestamp._deserialize_json(
            data["creationTime"]
        )
    if data.get("lastUpdateTime") is not None:
        import capo_iot_events.types.timestamp

        out["last_update_time"] = capo_iot_events.types.timestamp._deserialize_json(
            data["lastUpdateTime"]
        )
    if data.get("status") is not None:
        import capo_iot_events.types.detector_model_version_status

        out["status"] = (
            capo_iot_events.types.detector_model_version_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("evaluationMethod") is not None:
        import capo_iot_events.types.evaluation_method

        out["evaluation_method"] = (
            capo_iot_events.types.evaluation_method._deserialize_json(
                data["evaluationMethod"]
            )
        )
    return out
