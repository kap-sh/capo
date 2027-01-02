"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityBlockInstanceTypePreferenceSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.capacity_block_instance_type_preference

CapacityBlockInstanceTypePreferenceSet: TypeAlias = list[
    "capo_ec2.types.capacity_block_instance_type_preference.CapacityBlockInstanceTypePreference"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CapacityBlockInstanceTypePreferenceSet,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.capacity_block_instance_type_preference

        capo_ec2.types.capacity_block_instance_type_preference._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
