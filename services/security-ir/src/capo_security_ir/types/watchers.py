"""Generated from Smithy shape ``com.amazonaws.securityir#Watchers``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_security_ir.types.watcher

Watchers: TypeAlias = list["capo_security_ir.types.watcher.Watcher"]


# --- restJson1 ser/de ---
def _serialize_json(value: Watchers) -> list:
    import capo_security_ir.types.watcher

    out: list = []
    for item in value:
        out.append(capo_security_ir.types.watcher._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Watchers:
    import capo_security_ir.types.watcher

    out: Watchers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_security_ir.types.watcher._deserialize_json(item))
    return out


def _redact_sensitive(value: Watchers) -> list[Any]:
    import capo_security_ir.types.watcher

    return [capo_security_ir.types.watcher._redact_sensitive(item) for item in value]
