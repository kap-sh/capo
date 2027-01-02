"""Generated from Smithy shape ``com.amazonaws.quicksight#InboundConnectorTypeFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.inbound_connector_type

InboundConnectorTypeFilterList: TypeAlias = list[
    "capo_quicksight.types.inbound_connector_type.InboundConnectorType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: InboundConnectorTypeFilterList) -> list:
    import capo_quicksight.types.inbound_connector_type

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.inbound_connector_type._serialize_json(item))
    return out
