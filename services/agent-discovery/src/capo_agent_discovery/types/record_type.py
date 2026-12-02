"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#RecordType``."""

from typing import Literal, TypeAlias, cast

RecordType: TypeAlias = Literal[
    "AGENT",
    "TOOL",
    "SKILL",
    "CUSTOM",
    "GATEWAY",
    "WEB_BOT",
]


# --- restJson1 ser/de ---
def serialize_json(value: RecordType) -> str:
    return value


def deserialize_json(data: str) -> RecordType:
    return cast(RecordType, data)
