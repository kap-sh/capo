"""Generated from Smithy shape ``com.amazonaws.supplychain#DataIntegrationFlowSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_supplychain.types.data_integration_flow_source

DataIntegrationFlowSourceList: TypeAlias = list[
    "capo_supplychain.types.data_integration_flow_source.DataIntegrationFlowSource"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataIntegrationFlowSourceList) -> list:
    import capo_supplychain.types.data_integration_flow_source

    out: list = []
    for item in value:
        out.append(
            capo_supplychain.types.data_integration_flow_source._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> DataIntegrationFlowSourceList:
    import capo_supplychain.types.data_integration_flow_source

    out: DataIntegrationFlowSourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_supplychain.types.data_integration_flow_source._deserialize_json(item)
        )
    return out
