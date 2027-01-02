"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#StartVoiceToneAnalysisTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.voice_tone_analysis_task


class StartVoiceToneAnalysisTaskResponse(TypedDict, closed=True):
    voice_tone_analysis_task: NotRequired[
        "capo_chime_sdk_media_pipelines.types.voice_tone_analysis_task.VoiceToneAnalysisTask"
    ]
    """<p>The details of the voice tone analysis task.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartVoiceToneAnalysisTaskResponse:
    out: StartVoiceToneAnalysisTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("VoiceToneAnalysisTask") is not None:
        import capo_chime_sdk_media_pipelines.types.voice_tone_analysis_task

        out["voice_tone_analysis_task"] = (
            capo_chime_sdk_media_pipelines.types.voice_tone_analysis_task._deserialize_json(
                data["VoiceToneAnalysisTask"]
            )
        )
    return out
