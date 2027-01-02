"""Generated from Smithy shape ``com.amazonaws.textract#NotificationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.event_bridge_configuration


class NotificationConfiguration(TypedDict, closed=True):
    event_bridge_configuration: (
        "capo_textract.types.event_bridge_configuration.EventBridgeConfiguration"
    )
    """<p>Event bus settings.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NotificationConfiguration) -> dict:
    out: dict = {}
    import capo_textract.types.event_bridge_configuration

    out["EventBridgeConfiguration"] = (
        capo_textract.types.event_bridge_configuration._serialize_aws_json_1_1(
            value["event_bridge_configuration"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: NotificationConfiguration) -> dict:
    out: dict = {}
    import capo_textract.types.event_bridge_configuration

    out["EventBridgeConfiguration"] = (
        capo_textract.types.event_bridge_configuration._serialize_cbor(
            value["event_bridge_configuration"]
        )
    )
    return out
