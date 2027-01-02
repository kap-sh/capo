"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#CreateSipMediaApplicationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.sip_media_application


class CreateSipMediaApplicationResponse(TypedDict, closed=True):
    sip_media_application: NotRequired[
        "capo_chime_sdk_voice.types.sip_media_application.SipMediaApplication"
    ]
    """<p>The SIP media application details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateSipMediaApplicationResponse:
    out: CreateSipMediaApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("SipMediaApplication") is not None:
        import capo_chime_sdk_voice.types.sip_media_application

        out["sip_media_application"] = (
            capo_chime_sdk_voice.types.sip_media_application._deserialize_json(
                data["SipMediaApplication"]
            )
        )
    return out


def _redact_sensitive(value: CreateSipMediaApplicationResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sip_media_application" in value:
        import capo_chime_sdk_voice.types.sip_media_application

        out["sip_media_application"] = (
            capo_chime_sdk_voice.types.sip_media_application._redact_sensitive(
                value["sip_media_application"]
            )
        )
    return out
