"""Generated from Smithy shape ``com.amazonaws.datazone#PhysicalEndpoints``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.physical_endpoint

PhysicalEndpoints: TypeAlias = list[
    "capo_datazone.types.physical_endpoint.PhysicalEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PhysicalEndpoints:
    import capo_datazone.types.physical_endpoint

    out: PhysicalEndpoints = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.physical_endpoint._deserialize_json(item))
    return out


def _redact_sensitive(value: PhysicalEndpoints) -> list[Any]:
    import capo_datazone.types.physical_endpoint

    return [
        capo_datazone.types.physical_endpoint._redact_sensitive(item) for item in value
    ]
