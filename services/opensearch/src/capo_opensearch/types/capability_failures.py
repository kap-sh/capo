"""Generated from Smithy shape ``com.amazonaws.opensearch#CapabilityFailures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.capability_failure

CapabilityFailures: TypeAlias = list[
    "capo_opensearch.types.capability_failure.CapabilityFailure"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CapabilityFailures:
    import capo_opensearch.types.capability_failure

    out: CapabilityFailures = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.capability_failure._deserialize_json(item))
    return out
