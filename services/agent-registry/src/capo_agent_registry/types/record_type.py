"""Generated from Smithy shape ``com.amazonaws.agentregistry#RecordType``."""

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
def _deserialize_json(data: str) -> RecordType:
    return cast(RecordType, data)
