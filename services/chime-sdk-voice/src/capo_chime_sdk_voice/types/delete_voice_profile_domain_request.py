"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#DeleteVoiceProfileDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.non_empty_string256


class DeleteVoiceProfileDomainRequest(TypedDict, closed=True):
    voice_profile_domain_id: (
        "capo_chime_sdk_voice.types.non_empty_string256.NonEmptyString256"
    )
    """<p>The voice profile domain ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteVoiceProfileDomainRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteVoiceProfileDomainRequest:
    out: DeleteVoiceProfileDomainRequest = {}  # type: ignore[typeddict-item]
    if data.get("VoiceProfileDomainId") is not None:
        out["voice_profile_domain_id"] = data["VoiceProfileDomainId"]
    else:
        out["voice_profile_domain_id"] = ""
    return out
