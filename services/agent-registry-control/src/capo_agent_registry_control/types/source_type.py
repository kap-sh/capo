"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#SourceType``."""

from typing import Literal, TypeAlias, cast

SourceType: TypeAlias = Literal[
    "AWS::BedrockAgentCore::Runtime",
    "AWS::BedrockAgentCore::Gateway",
    "AWS::QuickSight::Agent",
    "AWS::DevOpsAgent::AgentSpace",
    "AWS::EKS::Deployment",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SourceType) -> str:
    return value


def _deserialize_json(data: str) -> SourceType:
    return cast(SourceType, data)
