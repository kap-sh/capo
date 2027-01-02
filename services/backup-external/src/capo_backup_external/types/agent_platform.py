"""Generated from Smithy shape ``com.amazonaws.backupexternal#AgentPlatform``."""

from typing import Literal, TypeAlias

AgentPlatform: TypeAlias = Literal[
    "WINDOWS",
    "LINUX_RPM",
    "LINUX_SUSE_RPM",
    "LINUX_DEB",
    "LINUX_SCRIPT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AgentPlatform) -> str:
    return value
