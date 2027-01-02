"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfDashRoleAudio``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.dash_role_audio

__listOfDashRoleAudio: TypeAlias = list[
    "capo_medialive.types.dash_role_audio.DashRoleAudio"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfDashRoleAudio) -> list:
    import capo_medialive.types.dash_role_audio

    out: list = []
    for item in value:
        out.append(capo_medialive.types.dash_role_audio._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfDashRoleAudio:
    import capo_medialive.types.dash_role_audio

    out: __listOfDashRoleAudio = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.dash_role_audio._deserialize_json(item))
    return out
