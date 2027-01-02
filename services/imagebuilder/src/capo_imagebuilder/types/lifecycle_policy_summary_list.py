"""Generated from Smithy shape ``com.amazonaws.imagebuilder#LifecyclePolicySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_policy_summary

LifecyclePolicySummaryList: TypeAlias = list[
    "capo_imagebuilder.types.lifecycle_policy_summary.LifecyclePolicySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LifecyclePolicySummaryList:
    import capo_imagebuilder.types.lifecycle_policy_summary

    out: LifecyclePolicySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.lifecycle_policy_summary._deserialize_json(item)
        )
    return out
