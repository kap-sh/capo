"""Generated from Smithy shape ``com.amazonaws.ec2#NewDhcpConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.new_dhcp_configuration

NewDhcpConfigurationList: TypeAlias = list[
    "capo_ec2.types.new_dhcp_configuration.NewDhcpConfiguration"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: NewDhcpConfigurationList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.new_dhcp_configuration

        capo_ec2.types.new_dhcp_configuration._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
