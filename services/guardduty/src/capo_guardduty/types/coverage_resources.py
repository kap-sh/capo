"""Generated from Smithy shape ``com.amazonaws.guardduty#CoverageResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.coverage_resource

CoverageResources: TypeAlias = list[
    "capo_guardduty.types.coverage_resource.CoverageResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CoverageResources:
    import capo_guardduty.types.coverage_resource

    out: CoverageResources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.coverage_resource._deserialize_json(item))
    return out
