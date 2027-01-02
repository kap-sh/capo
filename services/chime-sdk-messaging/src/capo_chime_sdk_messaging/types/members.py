"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#Members``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.identity

Members: TypeAlias = list["capo_chime_sdk_messaging.types.identity.Identity"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Members:
    import capo_chime_sdk_messaging.types.identity

    out: Members = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime_sdk_messaging.types.identity._deserialize_json(item))
    return out


def _redact_sensitive(value: Members) -> list[Any]:
    import capo_chime_sdk_messaging.types.identity

    return [
        capo_chime_sdk_messaging.types.identity._redact_sensitive(item)
        for item in value
    ]
