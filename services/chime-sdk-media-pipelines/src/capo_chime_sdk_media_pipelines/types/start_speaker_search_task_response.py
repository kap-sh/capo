"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#StartSpeakerSearchTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.speaker_search_task


class StartSpeakerSearchTaskResponse(TypedDict, closed=True):
    speaker_search_task: NotRequired[
        "capo_chime_sdk_media_pipelines.types.speaker_search_task.SpeakerSearchTask"
    ]
    """<p>The details of the speaker search task.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartSpeakerSearchTaskResponse:
    out: StartSpeakerSearchTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("SpeakerSearchTask") is not None:
        import capo_chime_sdk_media_pipelines.types.speaker_search_task

        out["speaker_search_task"] = (
            capo_chime_sdk_media_pipelines.types.speaker_search_task._deserialize_json(
                data["SpeakerSearchTask"]
            )
        )
    return out
