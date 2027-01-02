"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RecordTypeSchemaOverrideList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_agent_registry_control.types.record_type_schema_override

RecordTypeSchemaOverrideList: TypeAlias = list[
    "capo_agent_registry_control.types.record_type_schema_override.RecordTypeSchemaOverride"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RecordTypeSchemaOverrideList) -> list:
    import capo_agent_registry_control.types.record_type_schema_override

    out: list = []
    for item in value:
        out.append(
            capo_agent_registry_control.types.record_type_schema_override._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> RecordTypeSchemaOverrideList:
    import capo_agent_registry_control.types.record_type_schema_override

    out: RecordTypeSchemaOverrideList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_agent_registry_control.types.record_type_schema_override._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: RecordTypeSchemaOverrideList) -> list[Any]:
    import capo_agent_registry_control.types.record_type_schema_override

    return [
        capo_agent_registry_control.types.record_type_schema_override._redact_sensitive(
            item
        )
        for item in value
    ]
