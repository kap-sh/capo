"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#TranscriptionMessagesConcatenationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.artifacts_concatenation_state


class TranscriptionMessagesConcatenationConfiguration(TypedDict, closed=True):
    state: "capo_chime_sdk_media_pipelines.types.artifacts_concatenation_state.ArtifactsConcatenationState"
    """<p>Enables or disables the configuration object.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TranscriptionMessagesConcatenationConfiguration) -> dict:
    out: dict = {}
    import capo_chime_sdk_media_pipelines.types.artifacts_concatenation_state

    out["State"] = (
        capo_chime_sdk_media_pipelines.types.artifacts_concatenation_state._serialize_json(
            value["state"]
        )
    )
    return out


def _deserialize_json(data: dict) -> TranscriptionMessagesConcatenationConfiguration:
    out: TranscriptionMessagesConcatenationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_chime_sdk_media_pipelines.types.artifacts_concatenation_state

        out["state"] = (
            capo_chime_sdk_media_pipelines.types.artifacts_concatenation_state._deserialize_json(
                data["State"]
            )
        )
    else:
        import typing

        out["state"] = typing.cast(
            "capo_chime_sdk_media_pipelines.types.artifacts_concatenation_state.ArtifactsConcatenationState",
            "",
        )
    return out
