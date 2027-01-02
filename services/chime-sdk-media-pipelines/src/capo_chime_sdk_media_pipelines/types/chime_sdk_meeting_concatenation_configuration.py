"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#ChimeSdkMeetingConcatenationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_chime_sdk_media_pipelines.errors import DeserializationError

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.artifacts_concatenation_configuration


class ChimeSdkMeetingConcatenationConfiguration(TypedDict, closed=True):
    artifacts_configuration: "capo_chime_sdk_media_pipelines.types.artifacts_concatenation_configuration.ArtifactsConcatenationConfiguration"
    """<p>The configuration for the artifacts in an Amazon Chime SDK meeting concatenation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ChimeSdkMeetingConcatenationConfiguration) -> dict:
    out: dict = {}
    import capo_chime_sdk_media_pipelines.types.artifacts_concatenation_configuration

    out["ArtifactsConfiguration"] = (
        capo_chime_sdk_media_pipelines.types.artifacts_concatenation_configuration._serialize_json(
            value["artifacts_configuration"]
        )
    )
    return out


def _deserialize_json(data: dict) -> ChimeSdkMeetingConcatenationConfiguration:
    out: ChimeSdkMeetingConcatenationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ArtifactsConfiguration") is not None:
        import capo_chime_sdk_media_pipelines.types.artifacts_concatenation_configuration

        out["artifacts_configuration"] = (
            capo_chime_sdk_media_pipelines.types.artifacts_concatenation_configuration._deserialize_json(
                data["ArtifactsConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "ChimeSdkMeetingConcatenationConfiguration.artifacts_configuration required"
        )
    return out
