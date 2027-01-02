"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PutVoiceConnectorOriginationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.origination


class PutVoiceConnectorOriginationResponse(TypedDict, closed=True):
    origination: NotRequired["capo_chime_sdk_voice.types.origination.Origination"]
    """<p>The updated origination settings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutVoiceConnectorOriginationResponse:
    out: PutVoiceConnectorOriginationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Origination") is not None:
        import capo_chime_sdk_voice.types.origination

        out["origination"] = capo_chime_sdk_voice.types.origination._deserialize_json(
            data["Origination"]
        )
    return out
