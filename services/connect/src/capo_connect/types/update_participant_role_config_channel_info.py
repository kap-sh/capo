"""Generated from Smithy shape ``com.amazonaws.connect#UpdateParticipantRoleConfigChannelInfo``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connect.errors import SerializationError
from capo_connect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connect.types.chat_participant_role_config


class UpdateParticipantRoleConfigChannelInfoChatMember(TypedDict, closed=True):
    Chat: "capo_connect.types.chat_participant_role_config.ChatParticipantRoleConfig"


UpdateParticipantRoleConfigChannelInfo: TypeAlias = (
    UpdateParticipantRoleConfigChannelInfoChatMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateParticipantRoleConfigChannelInfo) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"UpdateParticipantRoleConfigChannelInfo: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Chat" in value:
        import capo_connect.types.chat_participant_role_config

        return {
            "Chat": capo_connect.types.chat_participant_role_config._serialize_json(
                value["Chat"]
            )
        }
    else:
        raise SerializationError(
            "UpdateParticipantRoleConfigChannelInfo: no variant present"
        )
