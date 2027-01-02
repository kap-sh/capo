"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#BlueprintOptimizationSamples``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.blueprint_optimization_sample

BlueprintOptimizationSamples: TypeAlias = list[
    "capo_bedrock_data_automation.types.blueprint_optimization_sample.BlueprintOptimizationSample"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BlueprintOptimizationSamples) -> list:
    import capo_bedrock_data_automation.types.blueprint_optimization_sample

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_data_automation.types.blueprint_optimization_sample._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> BlueprintOptimizationSamples:
    import capo_bedrock_data_automation.types.blueprint_optimization_sample

    out: BlueprintOptimizationSamples = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_data_automation.types.blueprint_optimization_sample._deserialize_json(
                item
            )
        )
    return out
