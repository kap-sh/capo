"""Generated from Smithy shape ``com.amazonaws.backupexternal#AgentPlatform``."""

from typing import Literal, TypeAlias, cast

AgentPlatform: TypeAlias = Literal[
    "WINDOWS",
    "LINUX_RPM",
    "LINUX_SUSE_RPM",
    "LINUX_DEB",
    "LINUX_SCRIPT",
]


# --- restJson1 ser/de ---
def serialize_json(value: AgentPlatform) -> str:
    return value


def deserialize_json(data: str) -> AgentPlatform:
    return cast(AgentPlatform, data)
