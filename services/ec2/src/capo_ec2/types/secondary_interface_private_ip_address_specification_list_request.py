"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryInterfacePrivateIpAddressSpecificationListRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.secondary_interface_private_ip_address_specification_request

SecondaryInterfacePrivateIpAddressSpecificationListRequest: TypeAlias = list[
    "capo_ec2.types.secondary_interface_private_ip_address_specification_request.SecondaryInterfacePrivateIpAddressSpecificationRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: SecondaryInterfacePrivateIpAddressSpecificationListRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.secondary_interface_private_ip_address_specification_request

        capo_ec2.types.secondary_interface_private_ip_address_specification_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
