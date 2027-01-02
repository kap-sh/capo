"""Generated from Smithy shape ``com.amazonaws.continuum#PackageDecisionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.package_decision_summary

PackageDecisionSummaryList: TypeAlias = list[
    "capo_continuum.types.package_decision_summary.PackageDecisionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PackageDecisionSummaryList:
    import capo_continuum.types.package_decision_summary

    out: PackageDecisionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_continuum.types.package_decision_summary._deserialize_json(item)
        )
    return out
