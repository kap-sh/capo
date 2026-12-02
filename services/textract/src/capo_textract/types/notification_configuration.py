"""Generated from Smithy shape ``com.amazonaws.textract#NotificationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_textract.errors import DeserializationError

if TYPE_CHECKING:
    import capo_textract.types.event_bridge_configuration


class NotificationConfiguration(TypedDict, closed=True):
    event_bridge_configuration: (
        "capo_textract.types.event_bridge_configuration.EventBridgeConfiguration"
    )
    """<p>Event bus settings.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: NotificationConfiguration) -> dict:
    out: dict = {}
    import capo_textract.types.event_bridge_configuration

    out["EventBridgeConfiguration"] = (
        capo_textract.types.event_bridge_configuration.serialize_aws_json_1_1(
            value["event_bridge_configuration"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> NotificationConfiguration:
    out: NotificationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EventBridgeConfiguration") is not None:
        import capo_textract.types.event_bridge_configuration

        out["event_bridge_configuration"] = (
            capo_textract.types.event_bridge_configuration.deserialize_aws_json_1_1(
                data["EventBridgeConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "NotificationConfiguration.event_bridge_configuration required"
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: NotificationConfiguration) -> dict:
    out: dict = {}
    import capo_textract.types.event_bridge_configuration

    out["EventBridgeConfiguration"] = (
        capo_textract.types.event_bridge_configuration.serialize_cbor(
            value["event_bridge_configuration"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> NotificationConfiguration:
    out: NotificationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EventBridgeConfiguration") is not None:
        import capo_textract.types.event_bridge_configuration

        out["event_bridge_configuration"] = (
            capo_textract.types.event_bridge_configuration.deserialize_cbor(
                data["EventBridgeConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "NotificationConfiguration.event_bridge_configuration required"
        )
    return out
