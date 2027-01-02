"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ConsolidationConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.custom_consolidation_configuration


class ConsolidationConfigurationCustomConsolidationConfigurationMember(
    TypedDict, closed=True
):
    customConsolidationConfiguration: "capo_bedrock_agentcore_control.types.custom_consolidation_configuration.CustomConsolidationConfiguration"


ConsolidationConfiguration: TypeAlias = (
    ConsolidationConfigurationCustomConsolidationConfigurationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConsolidationConfiguration:
    if data.get("customConsolidationConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.custom_consolidation_configuration

        return {
            "customConsolidationConfiguration": capo_bedrock_agentcore_control.types.custom_consolidation_configuration._deserialize_json(
                data["customConsolidationConfiguration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ConsolidationConfiguration: no recognized variant key"
        )


def _redact_sensitive(value: ConsolidationConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "customConsolidationConfiguration" in value:
        import capo_bedrock_agentcore_control.types.custom_consolidation_configuration

        out["customConsolidationConfiguration"] = (
            capo_bedrock_agentcore_control.types.custom_consolidation_configuration._redact_sensitive(
                value["customConsolidationConfiguration"]
            )
        )
    return out
