"""Generated from Smithy shape ``com.amazonaws.securityagent#ActorList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.actor

ActorList: TypeAlias = list["capo_securityagent.types.actor.Actor"]


# --- restJson1 ser/de ---
def _serialize_json(value: ActorList) -> list:
    import capo_securityagent.types.actor

    out: list = []
    for item in value:
        out.append(capo_securityagent.types.actor._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ActorList:
    import capo_securityagent.types.actor

    out: ActorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.actor._deserialize_json(item))
    return out


def _redact_sensitive(value: ActorList) -> list[Any]:
    import capo_securityagent.types.actor

    return [capo_securityagent.types.actor._redact_sensitive(item) for item in value]
