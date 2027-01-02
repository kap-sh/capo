"""Generated from Smithy shape ``com.amazonaws.iotevents#InputSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.input_arn
    import capo_iot_events.types.input_description
    import capo_iot_events.types.input_name
    import capo_iot_events.types.input_status
    import capo_iot_events.types.timestamp


class InputSummary(TypedDict, closed=True):
    input_name: NotRequired["capo_iot_events.types.input_name.InputName"]
    """<p>The name of the input.</p>"""
    input_description: NotRequired[
        "capo_iot_events.types.input_description.InputDescription"
    ]
    """<p>A brief description of the input.</p>"""
    input_arn: NotRequired["capo_iot_events.types.input_arn.InputArn"]
    """<p>The ARN of the input.</p>"""
    creation_time: NotRequired["capo_iot_events.types.timestamp.Timestamp"]
    """<p>The time the input was created.</p>"""
    last_update_time: NotRequired["capo_iot_events.types.timestamp.Timestamp"]
    """<p>The last time the input was updated.</p>"""
    status: NotRequired["capo_iot_events.types.input_status.InputStatus"]
    """<p>The status of the input.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InputSummary:
    out: InputSummary = {}  # type: ignore[typeddict-item]
    if data.get("inputName") is not None:
        out["input_name"] = data["inputName"]
    if data.get("inputDescription") is not None:
        out["input_description"] = data["inputDescription"]
    if data.get("inputArn") is not None:
        out["input_arn"] = data["inputArn"]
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
        import capo_iot_events.types.input_status

        out["status"] = capo_iot_events.types.input_status._deserialize_json(
            data["status"]
        )
    return out
