"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#CreateSipMediaApplicationCallResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.sip_media_application_call


class CreateSipMediaApplicationCallResponse(TypedDict, closed=True):
    sip_media_application_call: NotRequired[
        "capo_chime_sdk_voice.types.sip_media_application_call.SipMediaApplicationCall"
    ]
    """<p>The actual call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateSipMediaApplicationCallResponse:
    out: CreateSipMediaApplicationCallResponse = {}  # type: ignore[typeddict-item]
    if data.get("SipMediaApplicationCall") is not None:
        import capo_chime_sdk_voice.types.sip_media_application_call

        out["sip_media_application_call"] = (
            capo_chime_sdk_voice.types.sip_media_application_call._deserialize_json(
                data["SipMediaApplicationCall"]
            )
        )
    return out
