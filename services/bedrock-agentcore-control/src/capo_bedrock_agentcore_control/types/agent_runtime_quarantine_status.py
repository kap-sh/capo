"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#AgentRuntimeQuarantineStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The quarantine status of an AgentCore Runtime or endpoint.</p>"""
AgentRuntimeQuarantineStatus: TypeAlias = Literal[
    "QUARANTINING",
    "QUARANTINED",
    "UNQUARANTINING",
]


# --- restJson1 ser/de ---
def serialize_json(value: AgentRuntimeQuarantineStatus) -> str:
    return value


def deserialize_json(data: str) -> AgentRuntimeQuarantineStatus:
    return cast(AgentRuntimeQuarantineStatus, data)
