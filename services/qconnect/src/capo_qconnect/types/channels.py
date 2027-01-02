"""Generated from Smithy shape ``com.amazonaws.qconnect#Channels``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.channel

Channels: TypeAlias = list["capo_qconnect.types.channel.Channel"]


# --- restJson1 ser/de ---
def _serialize_json(value: Channels) -> list:
    return list(value)


def _deserialize_json(data: list) -> Channels:
    return [item for item in data if item is not None]


def _redact_sensitive(value: Channels) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
