"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ResolvedTargetResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.resolved_target_resource

ResolvedTargetResourceList: TypeAlias = list[
    "capo_resiliencehubv2.types.resolved_target_resource.ResolvedTargetResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResolvedTargetResourceList:
    import capo_resiliencehubv2.types.resolved_target_resource

    out: ResolvedTargetResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehubv2.types.resolved_target_resource._deserialize_json(item)
        )
    return out
