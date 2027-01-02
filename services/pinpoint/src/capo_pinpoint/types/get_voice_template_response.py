"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetVoiceTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.voice_template_response


class GetVoiceTemplateResponse(TypedDict, closed=True):
    voice_template_response: NotRequired[
        "capo_pinpoint.types.voice_template_response.VoiceTemplateResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetVoiceTemplateResponse:
    out: GetVoiceTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("VoiceTemplateResponse") is not None:
        import capo_pinpoint.types.voice_template_response

        out["voice_template_response"] = (
            capo_pinpoint.types.voice_template_response._deserialize_json(
                data["VoiceTemplateResponse"]
            )
        )
    return out
