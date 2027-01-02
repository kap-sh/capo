"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#ByoipCidrEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.generic_string
    import capo_global_accelerator.types.timestamp


class ByoipCidrEvent(TypedDict, closed=True):
    message: NotRequired["capo_global_accelerator.types.generic_string.GenericString"]
    """<p>A string that contains an <code>Event</code> message describing changes that you make in the status of an IP address range that you bring to Global Accelerator through bring your own IP address (BYOIP).</p>"""
    timestamp: NotRequired["capo_global_accelerator.types.timestamp.Timestamp"]
    """<p>A timestamp for when you make a status change for an IP address range that you bring to Global Accelerator through bring your own IP address (BYOIP).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ByoipCidrEvent:
    out: ByoipCidrEvent = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("Timestamp") is not None:
        import capo_global_accelerator.types.timestamp

        out["timestamp"] = (
            capo_global_accelerator.types.timestamp._deserialize_aws_json_1_1(
                data["Timestamp"]
            )
        )
    return out
