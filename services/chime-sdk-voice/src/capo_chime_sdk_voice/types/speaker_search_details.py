"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#SpeakerSearchDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.non_empty_string256
    import capo_chime_sdk_voice.types.speaker_search_result_list


class SpeakerSearchDetails(TypedDict, closed=True):
    results: NotRequired[
        "capo_chime_sdk_voice.types.speaker_search_result_list.SpeakerSearchResultList"
    ]
    """<p>The result value in the speaker search details.</p>"""
    voiceprint_generation_status: NotRequired[
        "capo_chime_sdk_voice.types.non_empty_string256.NonEmptyString256"
    ]
    """<p>The status of a voice print generation operation, <code>VoiceprintGenerationSuccess</code> or <code>VoiceprintGenerationFailure</code>..</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SpeakerSearchDetails:
    out: SpeakerSearchDetails = {}  # type: ignore[typeddict-item]
    if data.get("Results") is not None:
        import capo_chime_sdk_voice.types.speaker_search_result_list

        out["results"] = (
            capo_chime_sdk_voice.types.speaker_search_result_list._deserialize_json(
                data["Results"]
            )
        )
    if data.get("VoiceprintGenerationStatus") is not None:
        out["voiceprint_generation_status"] = data["VoiceprintGenerationStatus"]
    return out
