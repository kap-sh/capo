"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#CoreNetworkEndpointDnsIpInputItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53globalresolver.types.core_network_endpoint_dns_ip_input_item

CoreNetworkEndpointDnsIpInputItems: TypeAlias = list[
    "capo_route53globalresolver.types.core_network_endpoint_dns_ip_input_item.CoreNetworkEndpointDnsIpInputItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CoreNetworkEndpointDnsIpInputItems) -> list:
    import capo_route53globalresolver.types.core_network_endpoint_dns_ip_input_item

    out: list = []
    for item in value:
        out.append(
            capo_route53globalresolver.types.core_network_endpoint_dns_ip_input_item._serialize_json(
                item
            )
        )
    return out
