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
def _serialize_json(value: DeleteVoiceProfileDomainRequest) -> dict:
    out: dict = {}
    return out
