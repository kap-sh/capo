"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#UpdateSipMediaApplicationCallResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.sip_media_application_call


class UpdateSipMediaApplicationCallResponse(TypedDict, closed=True):
    sip_media_application_call: NotRequired[
        "capo_chime_sdk_voice.types.sip_media_application_call.SipMediaApplicationCall"
    ]
    """<p>A <code>Call</code> instance for a SIP media application.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateSipMediaApplicationCallResponse:
    out: UpdateSipMediaApplicationCallResponse = {}  # type: ignore[typeddict-item]
    if data.get("SipMediaApplicationCall") is not None:
        import capo_chime_sdk_voice.types.sip_media_application_call

        out["sip_media_application_call"] = (
            capo_chime_sdk_voice.types.sip_media_application_call._deserialize_json(
                data["SipMediaApplicationCall"]
            )
        )
    return out
