"""Generated from Smithy shape ``com.amazonaws.mediaconnect#AddBridgeOutputsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_bridge_output


class AddBridgeOutputsResponse(TypedDict, closed=True):
    bridge_arn: NotRequired["str"]
    """<p> The ARN of the bridge that you added outputs to.</p>"""
    outputs: NotRequired[
        "capo_mediaconnect.types.__list_of_bridge_output.__listOfBridgeOutput"
    ]
    """<p> The outputs that you added to this bridge.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddBridgeOutputsResponse:
    out: AddBridgeOutputsResponse = {}  # type: ignore[typeddict-item]
    if data.get("bridgeArn") is not None:
        out["bridge_arn"] = data["bridgeArn"]
    if data.get("outputs") is not None:
        import capo_mediaconnect.types.__list_of_bridge_output

        out["outputs"] = (
            capo_mediaconnect.types.__list_of_bridge_output._deserialize_json(
                data["outputs"]
            )
        )
    return out
