"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticPersonaConfigurationLookupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_persona_configuration_id

AgenticPersonaConfigurationLookupIdList: TypeAlias = list[
    "capo_workspaces.types.agentic_persona_configuration_id.AgenticPersonaConfigurationId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AgenticPersonaConfigurationLookupIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgenticPersonaConfigurationLookupIdList) -> list:
    return list(value)
