"""Generated from Smithy shape ``com.amazonaws.ec2#SubnetConfigurationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.subnet_configuration

SubnetConfigurationsList: TypeAlias = list[
    "capo_ec2.types.subnet_configuration.SubnetConfiguration"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: SubnetConfigurationsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.subnet_configuration

        capo_ec2.types.subnet_configuration._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
