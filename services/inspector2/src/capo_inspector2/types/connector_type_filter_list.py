"""Generated from Smithy shape ``com.amazonaws.inspector2#ConnectorTypeFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.connector_type_filter

ConnectorTypeFilterList: TypeAlias = list[
    "capo_inspector2.types.connector_type_filter.ConnectorTypeFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ConnectorTypeFilterList) -> list:
    import capo_inspector2.types.connector_type_filter

    out: list = []
    for item in value:
        out.append(capo_inspector2.types.connector_type_filter._serialize_json(item))
    return out
