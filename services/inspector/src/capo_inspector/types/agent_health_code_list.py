"""Generated from Smithy shape ``com.amazonaws.inspector#AgentHealthCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.agent_health_code

AgentHealthCodeList: TypeAlias = list[
    "capo_inspector.types.agent_health_code.AgentHealthCode"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AgentHealthCodeList) -> list:
    import capo_inspector.types.agent_health_code

    out: list = []
    for item in value:
        out.append(capo_inspector.types.agent_health_code._serialize_aws_json_1_1(item))
    return out
