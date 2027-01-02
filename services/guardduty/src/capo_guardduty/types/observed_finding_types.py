"""Generated from Smithy shape ``com.amazonaws.guardduty#ObservedFindingTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.observed_finding_type

ObservedFindingTypes: TypeAlias = list[
    "capo_guardduty.types.observed_finding_type.ObservedFindingType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ObservedFindingTypes:
    import capo_guardduty.types.observed_finding_type

    out: ObservedFindingTypes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.observed_finding_type._deserialize_json(item))
    return out
