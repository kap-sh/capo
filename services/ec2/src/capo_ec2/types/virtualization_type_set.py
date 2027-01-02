"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualizationTypeSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.virtualization_type

VirtualizationTypeSet: TypeAlias = list[
    "capo_ec2.types.virtualization_type.VirtualizationType"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VirtualizationTypeSet, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.virtualization_type

        capo_ec2.types.virtualization_type._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
