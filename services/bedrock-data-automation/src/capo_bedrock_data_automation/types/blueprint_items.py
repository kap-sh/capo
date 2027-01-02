"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#BlueprintItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.blueprint_item

BlueprintItems: TypeAlias = list[
    "capo_bedrock_data_automation.types.blueprint_item.BlueprintItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BlueprintItems) -> list:
    import capo_bedrock_data_automation.types.blueprint_item

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_data_automation.types.blueprint_item._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> BlueprintItems:
    import capo_bedrock_data_automation.types.blueprint_item

    out: BlueprintItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_data_automation.types.blueprint_item._deserialize_json(item)
        )
    return out
