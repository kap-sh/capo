"""Generated from Smithy shape ``com.amazonaws.emrcontainers#EndpointStates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr_containers.types.endpoint_state

EndpointStates: TypeAlias = list[
    "capo_emr_containers.types.endpoint_state.EndpointState"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EndpointStates) -> list:
    import capo_emr_containers.types.endpoint_state

    out: list = []
    for item in value:
        out.append(capo_emr_containers.types.endpoint_state._serialize_json(item))
    return out
