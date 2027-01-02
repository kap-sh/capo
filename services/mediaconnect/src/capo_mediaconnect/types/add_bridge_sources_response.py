"""Generated from Smithy shape ``com.amazonaws.mediaconnect#AddBridgeSourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_bridge_source


class AddBridgeSourcesResponse(TypedDict, closed=True):
    bridge_arn: NotRequired["str"]
    """<p> The ARN of the bridge that you added sources to.</p>"""
    sources: NotRequired[
        "capo_mediaconnect.types.__list_of_bridge_source.__listOfBridgeSource"
    ]
    """<p> The sources that you added to this bridge.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddBridgeSourcesResponse:
    out: AddBridgeSourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("bridgeArn") is not None:
        out["bridge_arn"] = data["bridgeArn"]
    if data.get("sources") is not None:
        import capo_mediaconnect.types.__list_of_bridge_source

        out["sources"] = (
            capo_mediaconnect.types.__list_of_bridge_source._deserialize_json(
                data["sources"]
            )
        )
    return out
