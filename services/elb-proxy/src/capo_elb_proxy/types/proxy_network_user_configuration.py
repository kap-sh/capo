"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyNetworkUserConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_ip_configuration
    import capo_elb_proxy.types.proxy_vpc_user_configuration


class ProxyNetworkUserConfiguration(TypedDict, closed=True):
    ip_configuration: "capo_elb_proxy.types.proxy_ip_configuration.ProxyIpConfiguration"
    """The IP configuration for the proxy."""
    vpc_configuration: (
        "capo_elb_proxy.types.proxy_vpc_user_configuration.ProxyVpcUserConfiguration"
    )
    """The VPC configuration for the proxy."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProxyNetworkUserConfiguration) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.proxy_ip_configuration

    out["ipConfiguration"] = (
        capo_elb_proxy.types.proxy_ip_configuration._serialize_cbor(
            value["ip_configuration"]
        )
    )
    import capo_elb_proxy.types.proxy_vpc_user_configuration

    out["vpcConfiguration"] = (
        capo_elb_proxy.types.proxy_vpc_user_configuration._serialize_cbor(
            value["vpc_configuration"]
        )
    )
    return out
