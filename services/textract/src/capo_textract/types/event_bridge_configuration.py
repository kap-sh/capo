"""Generated from Smithy shape ``com.amazonaws.textract#EventBridgeConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.state


class EventBridgeConfiguration(TypedDict, closed=True):
    state: "capo_textract.types.state.State"
    """<p>Set to <code>ENABLED</code> to send events to an event bus, or <code>DISABLED</code> to not send them.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventBridgeConfiguration) -> dict:
    out: dict = {}
    import capo_textract.types.state

    out["State"] = capo_textract.types.state._serialize_aws_json_1_1(value["state"])
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EventBridgeConfiguration) -> dict:
    out: dict = {}
    import capo_textract.types.state

    out["State"] = capo_textract.types.state._serialize_cbor(value["state"])
    return out
