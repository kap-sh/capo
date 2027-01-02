"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#Blueprints``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.blueprint_summary

Blueprints: TypeAlias = list[
    "capo_bedrock_data_automation.types.blueprint_summary.BlueprintSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Blueprints:
    import capo_bedrock_data_automation.types.blueprint_summary

    out: Blueprints = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_data_automation.types.blueprint_summary._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: Blueprints) -> list[Any]:
    import capo_bedrock_data_automation.types.blueprint_summary

    return [
        capo_bedrock_data_automation.types.blueprint_summary._redact_sensitive(item)
        for item in value
    ]
