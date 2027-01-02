"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RecordType``."""

from typing import Literal, TypeAlias, cast

"""<p>Record type enum for registry record classification</p>"""
RecordType: TypeAlias = Literal[
    "MCP",
    "AGENT",
    "CUSTOM",
    "SKILL",
    "GATEWAY",
    "WEB_BOT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RecordType) -> str:
    return value


def _deserialize_json(data: str) -> RecordType:
    return cast(RecordType, data)
