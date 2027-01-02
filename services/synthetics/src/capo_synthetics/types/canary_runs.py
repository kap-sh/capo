"""Generated from Smithy shape ``com.amazonaws.synthetics#CanaryRuns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_synthetics.types.canary_run

CanaryRuns: TypeAlias = list["capo_synthetics.types.canary_run.CanaryRun"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CanaryRuns:
    import capo_synthetics.types.canary_run

    out: CanaryRuns = []
    for item in data:
        if item is None:
            continue
        out.append(capo_synthetics.types.canary_run._deserialize_json(item))
    return out
