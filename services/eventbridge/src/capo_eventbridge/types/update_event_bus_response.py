"""Generated from Smithy shape ``com.amazonaws.eventbridge#UpdateEventBusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridge.types.dead_letter_config
    import capo_eventbridge.types.event_bus_description
    import capo_eventbridge.types.event_bus_name
    import capo_eventbridge.types.kms_key_identifier
    import capo_eventbridge.types.log_config
    import capo_eventbridge.types.string


class UpdateEventBusResponse(TypedDict, closed=True):
    arn: NotRequired["capo_eventbridge.types.string.String"]
    """<p>The event bus Amazon Resource Name (ARN).</p>"""
    name: NotRequired["capo_eventbridge.types.event_bus_name.EventBusName"]
    """<p>The event bus name.</p>"""
    kms_key_identifier: NotRequired[
        "capo_eventbridge.types.kms_key_identifier.KmsKeyIdentifier"
    ]
    """<p>The identifier of the KMS customer managed key for EventBridge to use to encrypt events on this event bus, if one has been specified.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-encryption.html">Data encryption in EventBridge</a> in the <i>Amazon EventBridge User Guide</i>.</p>"""
    description: NotRequired[
        "capo_eventbridge.types.event_bus_description.EventBusDescription"
    ]
    """<p>The event bus description.</p>"""
    dead_letter_config: NotRequired[
        "capo_eventbridge.types.dead_letter_config.DeadLetterConfig"
    ]
    log_config: NotRequired["capo_eventbridge.types.log_config.LogConfig"]
    """<p>The logging configuration settings for the event bus.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-bus-logs.html">Configuring logs for event buses</a> in the <i>EventBridge User Guide</i>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateEventBusResponse:
    out: UpdateEventBusResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("KmsKeyIdentifier") is not None:
        out["kms_key_identifier"] = data["KmsKeyIdentifier"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DeadLetterConfig") is not None:
        import capo_eventbridge.types.dead_letter_config

        out["dead_letter_config"] = (
            capo_eventbridge.types.dead_letter_config._deserialize_aws_json_1_1(
                data["DeadLetterConfig"]
            )
        )
    if data.get("LogConfig") is not None:
        import capo_eventbridge.types.log_config

        out["log_config"] = capo_eventbridge.types.log_config._deserialize_aws_json_1_1(
            data["LogConfig"]
        )
    return out
