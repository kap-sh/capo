"""Generated from Smithy shape ``com.amazonaws.supplychain#DataIntegrationFlowFieldPriorityDedupeFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_supplychain.types.data_integration_flow_field_priority_dedupe_field

DataIntegrationFlowFieldPriorityDedupeFieldList: TypeAlias = list[
    "capo_supplychain.types.data_integration_flow_field_priority_dedupe_field.DataIntegrationFlowFieldPriorityDedupeField"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataIntegrationFlowFieldPriorityDedupeFieldList) -> list:
    import capo_supplychain.types.data_integration_flow_field_priority_dedupe_field

    out: list = []
    for item in value:
        out.append(
            capo_supplychain.types.data_integration_flow_field_priority_dedupe_field._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> DataIntegrationFlowFieldPriorityDedupeFieldList:
    import capo_supplychain.types.data_integration_flow_field_priority_dedupe_field

    out: DataIntegrationFlowFieldPriorityDedupeFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_supplychain.types.data_integration_flow_field_priority_dedupe_field._deserialize_json(
                item
            )
        )
    return out
