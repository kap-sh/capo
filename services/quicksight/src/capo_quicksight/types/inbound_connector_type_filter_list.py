"""Generated from Smithy shape ``com.amazonaws.quicksight#InboundConnectorTypeFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.inbound_connector_type

InboundConnectorTypeFilterList: TypeAlias = list[
    "capo_quicksight.types.inbound_connector_type.InboundConnectorType"
]


# --- restJson1 ser/de ---
def serialize_json(value: InboundConnectorTypeFilterList) -> list:
    import capo_quicksight.types.inbound_connector_type

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.inbound_connector_type.serialize_json(item))
    return out


def deserialize_json(data: list) -> InboundConnectorTypeFilterList:
    import capo_quicksight.types.inbound_connector_type

    out: InboundConnectorTypeFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.inbound_connector_type.deserialize_json(item))
    return out
