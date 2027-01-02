"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityManagerConditionSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.capacity_manager_condition

CapacityManagerConditionSet: TypeAlias = list[
    "capo_ec2.types.capacity_manager_condition.CapacityManagerCondition"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CapacityManagerConditionSet, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.capacity_manager_condition

        capo_ec2.types.capacity_manager_condition._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
