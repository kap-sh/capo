"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#ListDecoderManifestSignalsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.next_token
    import capo_iotfleetwise.types.signal_decoders


class ListDecoderManifestSignalsResponse(TypedDict, closed=True):
    signal_decoders: NotRequired[
        "capo_iotfleetwise.types.signal_decoders.SignalDecoders"
    ]
    """<p> Information about a list of signals to decode. </p>"""
    next_token: NotRequired["capo_iotfleetwise.types.next_token.nextToken"]
    """<p> The token to retrieve the next set of results, or <code>null</code> if there are no more results. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListDecoderManifestSignalsResponse:
    out: ListDecoderManifestSignalsResponse = {}  # type: ignore[typeddict-item]
    if data.get("signalDecoders") is not None:
        import capo_iotfleetwise.types.signal_decoders

        out["signal_decoders"] = (
            capo_iotfleetwise.types.signal_decoders._deserialize_aws_json_1_0(
                data["signalDecoders"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
