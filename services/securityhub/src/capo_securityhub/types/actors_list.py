"""Generated from Smithy shape ``com.amazonaws.securityhub#ActorsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.actor

ActorsList: TypeAlias = list["capo_securityhub.types.actor.Actor"]


# --- restJson1 ser/de ---
def _serialize_json(value: ActorsList) -> list:
    import capo_securityhub.types.actor

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.actor._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ActorsList:
    import capo_securityhub.types.actor

    out: ActorsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.actor._deserialize_json(item))
    return out
