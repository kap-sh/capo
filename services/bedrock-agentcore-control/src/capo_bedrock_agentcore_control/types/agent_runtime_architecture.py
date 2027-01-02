"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#AgentRuntimeArchitecture``."""

from typing import Literal, TypeAlias, cast

"""<p>The CPU architecture the AgentCore Runtime runs on. Immutable after creation. The X86_64 architecture is supported only with Runtime platform version V2.</p>"""
AgentRuntimeArchitecture: TypeAlias = Literal[
    "ARM64",
    "X86_64",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AgentRuntimeArchitecture) -> str:
    return value


def _deserialize_json(data: str) -> AgentRuntimeArchitecture:
    return cast(AgentRuntimeArchitecture, data)
