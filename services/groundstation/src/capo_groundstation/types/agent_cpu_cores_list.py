"""Generated from Smithy shape ``com.amazonaws.groundstation#AgentCpuCoresList``."""

from typing import TypeAlias

AgentCpuCoresList: TypeAlias = list["int"]


# --- restJson1 ser/de ---
def _serialize_json(value: AgentCpuCoresList) -> list:
    return list(value)
