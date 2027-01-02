"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#InvalidSignalDecoder``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.fully_qualified_name
    import capo_iotfleetwise.types.message
    import capo_iotfleetwise.types.signal_decoder_failure_reason


class InvalidSignalDecoder(TypedDict, closed=True):
    name: NotRequired["capo_iotfleetwise.types.fully_qualified_name.FullyQualifiedName"]
    """<p>The name of a signal decoder that isn't valid.</p>"""
    reason: NotRequired[
        "capo_iotfleetwise.types.signal_decoder_failure_reason.SignalDecoderFailureReason"
    ]
    """<p>A message about why the signal decoder isn't valid.</p>"""
    hint: NotRequired["capo_iotfleetwise.types.message.message"]
    """<p>The possible cause for the invalid signal decoder.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> InvalidSignalDecoder:
    out: InvalidSignalDecoder = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("reason") is not None:
        import capo_iotfleetwise.types.signal_decoder_failure_reason

        out["reason"] = (
            capo_iotfleetwise.types.signal_decoder_failure_reason._deserialize_aws_json_1_0(
                data["reason"]
            )
        )
    if data.get("hint") is not None:
        out["hint"] = data["hint"]
    return out
