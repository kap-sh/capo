"""Generated from Smithy shape ``com.amazonaws.synthetics#CanariesLastRun``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_synthetics.types.canary_last_run

CanariesLastRun: TypeAlias = list["capo_synthetics.types.canary_last_run.CanaryLastRun"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CanariesLastRun:
    import capo_synthetics.types.canary_last_run

    out: CanariesLastRun = []
    for item in data:
        if item is None:
            continue
        out.append(capo_synthetics.types.canary_last_run._deserialize_json(item))
    return out
