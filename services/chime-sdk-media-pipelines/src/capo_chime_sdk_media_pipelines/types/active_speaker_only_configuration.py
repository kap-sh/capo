"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#ActiveSpeakerOnlyConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.active_speaker_position


class ActiveSpeakerOnlyConfiguration(TypedDict, closed=True):
    active_speaker_position: NotRequired[
        "capo_chime_sdk_media_pipelines.types.active_speaker_position.ActiveSpeakerPosition"
    ]
    """<p>The position of the <code>ActiveSpeakerOnly</code> video tile.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ActiveSpeakerOnlyConfiguration) -> dict:
    out: dict = {}
    if "active_speaker_position" in value:
        import capo_chime_sdk_media_pipelines.types.active_speaker_position

        out["ActiveSpeakerPosition"] = (
            capo_chime_sdk_media_pipelines.types.active_speaker_position._serialize_json(
                value["active_speaker_position"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ActiveSpeakerOnlyConfiguration:
    out: ActiveSpeakerOnlyConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ActiveSpeakerPosition") is not None:
        import capo_chime_sdk_media_pipelines.types.active_speaker_position

        out["active_speaker_position"] = (
            capo_chime_sdk_media_pipelines.types.active_speaker_position._deserialize_json(
                data["ActiveSpeakerPosition"]
            )
        )
    return out
