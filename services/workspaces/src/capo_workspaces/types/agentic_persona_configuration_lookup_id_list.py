"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticPersonaConfigurationLookupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_persona_configuration_id

AgenticPersonaConfigurationLookupIdList: TypeAlias = list[
    "capo_workspaces.types.agentic_persona_configuration_id.AgenticPersonaConfigurationId"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticPersonaConfigurationLookupIdList) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> AgenticPersonaConfigurationLookupIdList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticPersonaConfigurationLookupIdList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> AgenticPersonaConfigurationLookupIdList:
    return [item for item in data if item is not None]
