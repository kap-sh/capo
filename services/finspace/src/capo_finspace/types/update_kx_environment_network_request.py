"""Generated from Smithy shape ``com.amazonaws.finspace#UpdateKxEnvironmentNetworkRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.client_token
    import capo_finspace.types.custom_dns_configuration
    import capo_finspace.types.id_type
    import capo_finspace.types.transit_gateway_configuration


class UpdateKxEnvironmentNetworkRequest(TypedDict, closed=True):
    environment_id: "capo_finspace.types.id_type.IdType"
    """<p>A unique identifier for the kdb environment.</p>"""
    transit_gateway_configuration: NotRequired[
        "capo_finspace.types.transit_gateway_configuration.TransitGatewayConfiguration"
    ]
    """<p>Specifies the transit gateway and network configuration to connect the kdb environment to an internal network.</p>"""
    custom_dns_configuration: NotRequired[
        "capo_finspace.types.custom_dns_configuration.CustomDNSConfiguration"
    ]
    """<p>A list of DNS server name and server IP. This is used to set up Route-53 outbound resolvers.</p>"""
    client_token: NotRequired["capo_finspace.types.client_token.ClientToken"]
    """<p>A token that ensures idempotency. This token expires in 10 minutes.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateKxEnvironmentNetworkRequest) -> dict:
    out: dict = {}
    if "transit_gateway_configuration" in value:
        import capo_finspace.types.transit_gateway_configuration

        out["transitGatewayConfiguration"] = (
            capo_finspace.types.transit_gateway_configuration._serialize_json(
                value["transit_gateway_configuration"]
            )
        )
    if "custom_dns_configuration" in value:
        import capo_finspace.types.custom_dns_configuration

        out["customDNSConfiguration"] = (
            capo_finspace.types.custom_dns_configuration._serialize_json(
                value["custom_dns_configuration"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
