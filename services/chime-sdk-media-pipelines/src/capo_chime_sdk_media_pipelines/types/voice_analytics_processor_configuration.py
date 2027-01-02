"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#VoiceAnalyticsProcessorConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.voice_analytics_configuration_status


class VoiceAnalyticsProcessorConfiguration(TypedDict, closed=True):
    speaker_search_status: NotRequired[
        "capo_chime_sdk_media_pipelines.types.voice_analytics_configuration_status.VoiceAnalyticsConfigurationStatus"
    ]
    """<p>The status of the speaker search task.</p>"""
    voice_tone_analysis_status: NotRequired[
        "capo_chime_sdk_media_pipelines.types.voice_analytics_configuration_status.VoiceAnalyticsConfigurationStatus"
    ]
    """<p>The status of the voice tone analysis task.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VoiceAnalyticsProcessorConfiguration) -> dict:
    out: dict = {}
    if "speaker_search_status" in value:
        import capo_chime_sdk_media_pipelines.types.voice_analytics_configuration_status

        out["SpeakerSearchStatus"] = (
            capo_chime_sdk_media_pipelines.types.voice_analytics_configuration_status._serialize_json(
                value["speaker_search_status"]
            )
        )
    if "voice_tone_analysis_status" in value:
        import capo_chime_sdk_media_pipelines.types.voice_analytics_configuration_status

        out["VoiceToneAnalysisStatus"] = (
            capo_chime_sdk_media_pipelines.types.voice_analytics_configuration_status._serialize_json(
                value["voice_tone_analysis_status"]
            )
        )
    return out


def _deserialize_json(data: dict) -> VoiceAnalyticsProcessorConfiguration:
    out: VoiceAnalyticsProcessorConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("SpeakerSearchStatus") is not None:
        import capo_chime_sdk_media_pipelines.types.voice_analytics_configuration_status

        out["speaker_search_status"] = (
            capo_chime_sdk_media_pipelines.types.voice_analytics_configuration_status._deserialize_json(
                data["SpeakerSearchStatus"]
            )
        )
    if data.get("VoiceToneAnalysisStatus") is not None:
        import capo_chime_sdk_media_pipelines.types.voice_analytics_configuration_status

        out["voice_tone_analysis_status"] = (
            capo_chime_sdk_media_pipelines.types.voice_analytics_configuration_status._deserialize_json(
                data["VoiceToneAnalysisStatus"]
            )
        )
    return out
