"""Generated from Smithy shape ``com.amazonaws.securityagent#ActorMessageList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.actor_message

ActorMessageList: TypeAlias = list[
    "capo_securityagent.types.actor_message.ActorMessage"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ActorMessageList:
    import capo_securityagent.types.actor_message

    out: ActorMessageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.actor_message._deserialize_json(item))
    return out


def _redact_sensitive(value: ActorMessageList) -> list[Any]:
    import capo_securityagent.types.actor_message

    return [
        capo_securityagent.types.actor_message._redact_sensitive(item) for item in value
    ]
