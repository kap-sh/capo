"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#UpsertEntitiesInfo``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.upsert_entity_info

UpsertEntitiesInfo: TypeAlias = list[
    "capo_bedrock_data_automation.types.upsert_entity_info.UpsertEntityInfo"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpsertEntitiesInfo) -> list:
    import capo_bedrock_data_automation.types.upsert_entity_info

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_data_automation.types.upsert_entity_info._serialize_json(item)
        )
    return out


def _redact_sensitive(value: UpsertEntitiesInfo) -> list[Any]:
    import capo_bedrock_data_automation.types.upsert_entity_info

    return [
        capo_bedrock_data_automation.types.upsert_entity_info._redact_sensitive(item)
        for item in value
    ]
