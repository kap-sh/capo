"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#UpdateVoiceProfileDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.non_empty_string256
    import capo_chime_sdk_voice.types.voice_profile_domain_description
    import capo_chime_sdk_voice.types.voice_profile_domain_name


class UpdateVoiceProfileDomainRequest(TypedDict, closed=True):
    voice_profile_domain_id: (
        "capo_chime_sdk_voice.types.non_empty_string256.NonEmptyString256"
    )
    """<p>The domain ID.</p>"""
    name: NotRequired[
        "capo_chime_sdk_voice.types.voice_profile_domain_name.VoiceProfileDomainName"
    ]
    """<p>The name of the voice profile domain.</p>"""
    description: NotRequired[
        "capo_chime_sdk_voice.types.voice_profile_domain_description.VoiceProfileDomainDescription"
    ]
    """<p>The description of the voice profile domain.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateVoiceProfileDomainRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    return out


def deserialize_json(data: dict) -> UpdateVoiceProfileDomainRequest:
    out: UpdateVoiceProfileDomainRequest = {}  # type: ignore[typeddict-item]
    if data.get("VoiceProfileDomainId") is not None:
        out["voice_profile_domain_id"] = data["VoiceProfileDomainId"]
    else:
        out["voice_profile_domain_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
