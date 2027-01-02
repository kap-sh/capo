"""Generated from Smithy shape ``com.amazonaws.ec2#ReservedInstancesConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.reserved_instances_configuration

ReservedInstancesConfigurationList: TypeAlias = list[
    "capo_ec2.types.reserved_instances_configuration.ReservedInstancesConfiguration"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ReservedInstancesConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.reserved_instances_configuration

        capo_ec2.types.reserved_instances_configuration._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
