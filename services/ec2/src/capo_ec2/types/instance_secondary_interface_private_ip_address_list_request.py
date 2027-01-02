"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceSecondaryInterfacePrivateIpAddressListRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.instance_secondary_interface_private_ip_address_request

InstanceSecondaryInterfacePrivateIpAddressListRequest: TypeAlias = list[
    "capo_ec2.types.instance_secondary_interface_private_ip_address_request.InstanceSecondaryInterfacePrivateIpAddressRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: InstanceSecondaryInterfacePrivateIpAddressListRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.instance_secondary_interface_private_ip_address_request

        capo_ec2.types.instance_secondary_interface_private_ip_address_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
