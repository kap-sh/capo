"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ComputationModelResolveToResourceSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.computation_model_resolve_to_resource_summary

ComputationModelResolveToResourceSummaries: TypeAlias = list[
    "capo_iotsitewise.types.computation_model_resolve_to_resource_summary.ComputationModelResolveToResourceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ComputationModelResolveToResourceSummaries:
    import capo_iotsitewise.types.computation_model_resolve_to_resource_summary

    out: ComputationModelResolveToResourceSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.computation_model_resolve_to_resource_summary._deserialize_json(
                item
            )
        )
    return out
