"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#ChannelDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.channel_id
    import capo_chime_sdk_media_pipelines.types.participant_role


class ChannelDefinition(TypedDict, closed=True):
    channel_id: "capo_chime_sdk_media_pipelines.types.channel_id.ChannelId"
    """<p>The channel ID.</p>"""
    participant_role: NotRequired[
        "capo_chime_sdk_media_pipelines.types.participant_role.ParticipantRole"
    ]
    """<p>Specifies whether the audio in a channel belongs to the <code>AGENT</code> or <code>CUSTOMER</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ChannelDefinition) -> dict:
    out: dict = {}
    out["ChannelId"] = value.get("channel_id", 0)
    if "participant_role" in value:
        import capo_chime_sdk_media_pipelines.types.participant_role

        out["ParticipantRole"] = (
            capo_chime_sdk_media_pipelines.types.participant_role._serialize_json(
                value["participant_role"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ChannelDefinition:
    out: ChannelDefinition = {}  # type: ignore[typeddict-item]
    if data.get("ChannelId") is not None:
        out["channel_id"] = data["ChannelId"]
    else:
        out["channel_id"] = 0
    if data.get("ParticipantRole") is not None:
        import capo_chime_sdk_media_pipelines.types.participant_role

        out["participant_role"] = (
            capo_chime_sdk_media_pipelines.types.participant_role._deserialize_json(
                data["ParticipantRole"]
            )
        )
    return out
