"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#ArtifactsConcatenationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_chime_sdk_media_pipelines.errors import DeserializationError

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.audio_concatenation_configuration
    import capo_chime_sdk_media_pipelines.types.composited_video_concatenation_configuration
    import capo_chime_sdk_media_pipelines.types.content_concatenation_configuration
    import capo_chime_sdk_media_pipelines.types.data_channel_concatenation_configuration
    import capo_chime_sdk_media_pipelines.types.meeting_events_concatenation_configuration
    import capo_chime_sdk_media_pipelines.types.transcription_messages_concatenation_configuration
    import capo_chime_sdk_media_pipelines.types.video_concatenation_configuration


class ArtifactsConcatenationConfiguration(TypedDict, closed=True):
    audio: "capo_chime_sdk_media_pipelines.types.audio_concatenation_configuration.AudioConcatenationConfiguration"
    """<p>The configuration for the audio artifacts concatenation.</p>"""
    video: "capo_chime_sdk_media_pipelines.types.video_concatenation_configuration.VideoConcatenationConfiguration"
    """<p>The configuration for the video artifacts concatenation.</p>"""
    content: "capo_chime_sdk_media_pipelines.types.content_concatenation_configuration.ContentConcatenationConfiguration"
    """<p>The configuration for the content artifacts concatenation.</p>"""
    data_channel: "capo_chime_sdk_media_pipelines.types.data_channel_concatenation_configuration.DataChannelConcatenationConfiguration"
    """<p>The configuration for the data channel artifacts concatenation.</p>"""
    transcription_messages: "capo_chime_sdk_media_pipelines.types.transcription_messages_concatenation_configuration.TranscriptionMessagesConcatenationConfiguration"
    """<p>The configuration for the transcription messages artifacts concatenation.</p>"""
    meeting_events: "capo_chime_sdk_media_pipelines.types.meeting_events_concatenation_configuration.MeetingEventsConcatenationConfiguration"
    """<p>The configuration for the meeting events artifacts concatenation.</p>"""
    composited_video: "capo_chime_sdk_media_pipelines.types.composited_video_concatenation_configuration.CompositedVideoConcatenationConfiguration"
    """<p>The configuration for the composited video artifacts concatenation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ArtifactsConcatenationConfiguration) -> dict:
    out: dict = {}
    import capo_chime_sdk_media_pipelines.types.audio_concatenation_configuration

    out["Audio"] = (
        capo_chime_sdk_media_pipelines.types.audio_concatenation_configuration._serialize_json(
            value["audio"]
        )
    )
    import capo_chime_sdk_media_pipelines.types.video_concatenation_configuration

    out["Video"] = (
        capo_chime_sdk_media_pipelines.types.video_concatenation_configuration._serialize_json(
            value["video"]
        )
    )
    import capo_chime_sdk_media_pipelines.types.content_concatenation_configuration

    out["Content"] = (
        capo_chime_sdk_media_pipelines.types.content_concatenation_configuration._serialize_json(
            value["content"]
        )
    )
    import capo_chime_sdk_media_pipelines.types.data_channel_concatenation_configuration

    out["DataChannel"] = (
        capo_chime_sdk_media_pipelines.types.data_channel_concatenation_configuration._serialize_json(
            value["data_channel"]
        )
    )
    import capo_chime_sdk_media_pipelines.types.transcription_messages_concatenation_configuration

    out["TranscriptionMessages"] = (
        capo_chime_sdk_media_pipelines.types.transcription_messages_concatenation_configuration._serialize_json(
            value["transcription_messages"]
        )
    )
    import capo_chime_sdk_media_pipelines.types.meeting_events_concatenation_configuration

    out["MeetingEvents"] = (
        capo_chime_sdk_media_pipelines.types.meeting_events_concatenation_configuration._serialize_json(
            value["meeting_events"]
        )
    )
    import capo_chime_sdk_media_pipelines.types.composited_video_concatenation_configuration

    out["CompositedVideo"] = (
        capo_chime_sdk_media_pipelines.types.composited_video_concatenation_configuration._serialize_json(
            value["composited_video"]
        )
    )
    return out


def _deserialize_json(data: dict) -> ArtifactsConcatenationConfiguration:
    out: ArtifactsConcatenationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Audio") is not None:
        import capo_chime_sdk_media_pipelines.types.audio_concatenation_configuration

        out["audio"] = (
            capo_chime_sdk_media_pipelines.types.audio_concatenation_configuration._deserialize_json(
                data["Audio"]
            )
        )
    else:
        raise DeserializationError("ArtifactsConcatenationConfiguration.audio required")
    if data.get("Video") is not None:
        import capo_chime_sdk_media_pipelines.types.video_concatenation_configuration

        out["video"] = (
            capo_chime_sdk_media_pipelines.types.video_concatenation_configuration._deserialize_json(
                data["Video"]
            )
        )
    else:
        raise DeserializationError("ArtifactsConcatenationConfiguration.video required")
    if data.get("Content") is not None:
        import capo_chime_sdk_media_pipelines.types.content_concatenation_configuration

        out["content"] = (
            capo_chime_sdk_media_pipelines.types.content_concatenation_configuration._deserialize_json(
                data["Content"]
            )
        )
    else:
        raise DeserializationError(
            "ArtifactsConcatenationConfiguration.content required"
        )
    if data.get("DataChannel") is not None:
        import capo_chime_sdk_media_pipelines.types.data_channel_concatenation_configuration

        out["data_channel"] = (
            capo_chime_sdk_media_pipelines.types.data_channel_concatenation_configuration._deserialize_json(
                data["DataChannel"]
            )
        )
    else:
        raise DeserializationError(
            "ArtifactsConcatenationConfiguration.data_channel required"
        )
    if data.get("TranscriptionMessages") is not None:
        import capo_chime_sdk_media_pipelines.types.transcription_messages_concatenation_configuration

        out["transcription_messages"] = (
            capo_chime_sdk_media_pipelines.types.transcription_messages_concatenation_configuration._deserialize_json(
                data["TranscriptionMessages"]
            )
        )
    else:
        raise DeserializationError(
            "ArtifactsConcatenationConfiguration.transcription_messages required"
        )
    if data.get("MeetingEvents") is not None:
        import capo_chime_sdk_media_pipelines.types.meeting_events_concatenation_configuration

        out["meeting_events"] = (
            capo_chime_sdk_media_pipelines.types.meeting_events_concatenation_configuration._deserialize_json(
                data["MeetingEvents"]
            )
        )
    else:
        raise DeserializationError(
            "ArtifactsConcatenationConfiguration.meeting_events required"
        )
    if data.get("CompositedVideo") is not None:
        import capo_chime_sdk_media_pipelines.types.composited_video_concatenation_configuration

        out["composited_video"] = (
            capo_chime_sdk_media_pipelines.types.composited_video_concatenation_configuration._deserialize_json(
                data["CompositedVideo"]
            )
        )
    else:
        raise DeserializationError(
            "ArtifactsConcatenationConfiguration.composited_video required"
        )
    return out
