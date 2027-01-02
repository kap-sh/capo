"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ServiceStates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.service_state

ServiceStates: TypeAlias = list[
    "capo_application_signals.types.service_state.ServiceState"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceStates:
    import capo_application_signals.types.service_state

    out: ServiceStates = []
    for item in data:
        if item is None:
            continue
        out.append(capo_application_signals.types.service_state._deserialize_json(item))
    return out
