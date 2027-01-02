"""Generated from Smithy shape ``com.amazonaws.panorama#ReportedRuntimeContextStates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.reported_runtime_context_state

ReportedRuntimeContextStates: TypeAlias = list[
    "capo_panorama.types.reported_runtime_context_state.ReportedRuntimeContextState"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReportedRuntimeContextStates:
    import capo_panorama.types.reported_runtime_context_state

    out: ReportedRuntimeContextStates = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_panorama.types.reported_runtime_context_state._deserialize_json(item)
        )
    return out
