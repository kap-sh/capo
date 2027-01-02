"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ModifyConsolidationConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.custom_consolidation_configuration_input


class ModifyConsolidationConfigurationCustomConsolidationConfigurationMember(
    TypedDict, closed=True
):
    customConsolidationConfiguration: "capo_bedrock_agentcore_control.types.custom_consolidation_configuration_input.CustomConsolidationConfigurationInput"


ModifyConsolidationConfiguration: TypeAlias = (
    ModifyConsolidationConfigurationCustomConsolidationConfigurationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ModifyConsolidationConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ModifyConsolidationConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "customConsolidationConfiguration" in value:
        import capo_bedrock_agentcore_control.types.custom_consolidation_configuration_input

        return {
            "customConsolidationConfiguration": capo_bedrock_agentcore_control.types.custom_consolidation_configuration_input._serialize_json(
                value["customConsolidationConfiguration"]
            )
        }
    else:
        raise SerializationError("ModifyConsolidationConfiguration: no variant present")


def _redact_sensitive(value: ModifyConsolidationConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "customConsolidationConfiguration" in value:
        import capo_bedrock_agentcore_control.types.custom_consolidation_configuration_input

        out["customConsolidationConfiguration"] = (
            capo_bedrock_agentcore_control.types.custom_consolidation_configuration_input._redact_sensitive(
                value["customConsolidationConfiguration"]
            )
        )
    return out
