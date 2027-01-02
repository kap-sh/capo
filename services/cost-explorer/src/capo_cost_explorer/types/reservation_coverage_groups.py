"""Generated from Smithy shape ``com.amazonaws.costexplorer#ReservationCoverageGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.reservation_coverage_group

ReservationCoverageGroups: TypeAlias = list[
    "capo_cost_explorer.types.reservation_coverage_group.ReservationCoverageGroup"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReservationCoverageGroups:
    import capo_cost_explorer.types.reservation_coverage_group

    out: ReservationCoverageGroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.reservation_coverage_group._deserialize_aws_json_1_1(
                item
            )
        )
    return out
