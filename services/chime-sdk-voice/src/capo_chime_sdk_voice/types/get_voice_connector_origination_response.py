"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#GetVoiceConnectorOriginationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.origination


class GetVoiceConnectorOriginationResponse(TypedDict, closed=True):
    origination: NotRequired["capo_chime_sdk_voice.types.origination.Origination"]
    """<p>The origination setting details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetVoiceConnectorOriginationResponse:
    out: GetVoiceConnectorOriginationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Origination") is not None:
        import capo_chime_sdk_voice.types.origination

        out["origination"] = capo_chime_sdk_voice.types.origination._deserialize_json(
            data["Origination"]
        )
    return out
