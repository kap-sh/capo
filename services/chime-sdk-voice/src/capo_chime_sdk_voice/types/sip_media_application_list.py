"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#SipMediaApplicationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.sip_media_application

SipMediaApplicationList: TypeAlias = list[
    "capo_chime_sdk_voice.types.sip_media_application.SipMediaApplication"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SipMediaApplicationList:
    import capo_chime_sdk_voice.types.sip_media_application

    out: SipMediaApplicationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_voice.types.sip_media_application._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: SipMediaApplicationList) -> list[Any]:
    import capo_chime_sdk_voice.types.sip_media_application

    return [
        capo_chime_sdk_voice.types.sip_media_application._redact_sensitive(item)
        for item in value
    ]
