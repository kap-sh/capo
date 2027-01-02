"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyIpConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_elb_proxy.errors import DeserializationError

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_ip_addressing_configuration


class ProxyIpConfiguration(TypedDict, closed=True):
    ip_addressing_configuration: "capo_elb_proxy.types.proxy_ip_addressing_configuration.ProxyIpAddressingConfiguration"
    """The IP addressing configuration for the proxy."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProxyIpConfiguration) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.proxy_ip_addressing_configuration

    out["ipAddressingConfiguration"] = (
        capo_elb_proxy.types.proxy_ip_addressing_configuration._serialize_cbor(
            value["ip_addressing_configuration"]
        )
    )
    return out


def _deserialize_cbor(data: dict) -> ProxyIpConfiguration:
    out: ProxyIpConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ipAddressingConfiguration") is not None:
        import capo_elb_proxy.types.proxy_ip_addressing_configuration

        out["ip_addressing_configuration"] = (
            capo_elb_proxy.types.proxy_ip_addressing_configuration._deserialize_cbor(
                data["ipAddressingConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "ProxyIpConfiguration.ip_addressing_configuration required"
        )
    return out
