"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ServiceGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.service_group

ServiceGroups: TypeAlias = list[
    "capo_application_signals.types.service_group.ServiceGroup"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceGroups:
    import capo_application_signals.types.service_group

    out: ServiceGroups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_application_signals.types.service_group._deserialize_json(item))
    return out
