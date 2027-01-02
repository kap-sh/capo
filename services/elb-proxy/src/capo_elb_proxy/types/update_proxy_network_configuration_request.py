"""Generated from Smithy shape ``com.amazonaws.elbproxy#UpdateProxyNetworkConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_identifier
    import capo_elb_proxy.types.update_proxy_vpc_configuration


class UpdateProxyNetworkConfigurationRequest(TypedDict, closed=True):
    proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier"
    """The Amazon Resource Name (ARN) of the proxy."""
    vpc_configuration: "capo_elb_proxy.types.update_proxy_vpc_configuration.UpdateProxyVpcConfiguration"
    """The updated VPC configuration for the proxy."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateProxyNetworkConfigurationRequest) -> dict:
    out: dict = {}
    out["proxyIdentifier"] = value["proxy_identifier"]
    import capo_elb_proxy.types.update_proxy_vpc_configuration

    out["vpcConfiguration"] = (
        capo_elb_proxy.types.update_proxy_vpc_configuration._serialize_cbor(
            value["vpc_configuration"]
        )
    )
    return out
