"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ServiceDependencies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.service_dependency

ServiceDependencies: TypeAlias = list[
    "capo_application_signals.types.service_dependency.ServiceDependency"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceDependencies:
    import capo_application_signals.types.service_dependency

    out: ServiceDependencies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_signals.types.service_dependency._deserialize_json(item)
        )
    return out
