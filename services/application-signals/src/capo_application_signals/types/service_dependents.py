"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ServiceDependents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.service_dependent

ServiceDependents: TypeAlias = list[
    "capo_application_signals.types.service_dependent.ServiceDependent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceDependents:
    import capo_application_signals.types.service_dependent

    out: ServiceDependents = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_signals.types.service_dependent._deserialize_json(item)
        )
    return out
