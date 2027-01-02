"""Generated from Smithy shape ``com.amazonaws.wellarchitected#WorkloadNonAwsRegions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.workload_non_aws_region

WorkloadNonAwsRegions: TypeAlias = list[
    "capo_wellarchitected.types.workload_non_aws_region.WorkloadNonAwsRegion"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WorkloadNonAwsRegions) -> list:
    return list(value)


def _deserialize_json(data: list) -> WorkloadNonAwsRegions:
    return [item for item in data if item is not None]
