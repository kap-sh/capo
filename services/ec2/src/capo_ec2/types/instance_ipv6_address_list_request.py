"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceIpv6AddressListRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.instance_ipv6_address_request

InstanceIpv6AddressListRequest: TypeAlias = list[
    "capo_ec2.types.instance_ipv6_address_request.InstanceIpv6AddressRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: InstanceIpv6AddressListRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.instance_ipv6_address_request

        capo_ec2.types.instance_ipv6_address_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
