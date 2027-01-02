"""Generated from Smithy shape ``com.amazonaws.entityresolution#IdMappingWorkflowRuleDefinitionType``."""

from typing import Literal, TypeAlias, cast

IdMappingWorkflowRuleDefinitionType: TypeAlias = Literal[
    "SOURCE",
    "TARGET",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IdMappingWorkflowRuleDefinitionType) -> str:
    return value


def _deserialize_json(data: str) -> IdMappingWorkflowRuleDefinitionType:
    return cast(IdMappingWorkflowRuleDefinitionType, data)
