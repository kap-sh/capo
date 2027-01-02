"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ServiceOperations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.service_operation

ServiceOperations: TypeAlias = list[
    "capo_application_signals.types.service_operation.ServiceOperation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceOperations:
    import capo_application_signals.types.service_operation

    out: ServiceOperations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_signals.types.service_operation._deserialize_json(item)
        )
    return out
