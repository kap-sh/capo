"""Generated from Smithy shape ``com.amazonaws.costexplorer#ReservationUtilizationGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.reservation_utilization_group

ReservationUtilizationGroups: TypeAlias = list[
    "capo_cost_explorer.types.reservation_utilization_group.ReservationUtilizationGroup"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReservationUtilizationGroups:
    import capo_cost_explorer.types.reservation_utilization_group

    out: ReservationUtilizationGroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.reservation_utilization_group._deserialize_aws_json_1_1(
                item
            )
        )
    return out
