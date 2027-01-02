"""Generated from Smithy shape ``com.amazonaws.securityagent#IntegratedResourceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.integrated_resource_summary

IntegratedResourceSummaryList: TypeAlias = list[
    "capo_securityagent.types.integrated_resource_summary.IntegratedResourceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntegratedResourceSummaryList:
    import capo_securityagent.types.integrated_resource_summary

    out: IntegratedResourceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityagent.types.integrated_resource_summary._deserialize_json(item)
        )
    return out
