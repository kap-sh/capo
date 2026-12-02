"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyNetworkUserConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_elb_proxy.errors import DeserializationError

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
def serialize_cbor(value: ProxyNetworkUserConfiguration) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.proxy_ip_configuration

    out["ipConfiguration"] = capo_elb_proxy.types.proxy_ip_configuration.serialize_cbor(
        value["ip_configuration"]
    )
    import capo_elb_proxy.types.proxy_vpc_user_configuration

    out["vpcConfiguration"] = (
        capo_elb_proxy.types.proxy_vpc_user_configuration.serialize_cbor(
            value["vpc_configuration"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> ProxyNetworkUserConfiguration:
    out: ProxyNetworkUserConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ipConfiguration") is not None:
        import capo_elb_proxy.types.proxy_ip_configuration

        out["ip_configuration"] = (
            capo_elb_proxy.types.proxy_ip_configuration.deserialize_cbor(
                data["ipConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "ProxyNetworkUserConfiguration.ip_configuration required"
        )
    if data.get("vpcConfiguration") is not None:
        import capo_elb_proxy.types.proxy_vpc_user_configuration

        out["vpc_configuration"] = (
            capo_elb_proxy.types.proxy_vpc_user_configuration.deserialize_cbor(
                data["vpcConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "ProxyNetworkUserConfiguration.vpc_configuration required"
        )
    return out
