"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyIpAddressingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_ipv4_addressability
    import capo_elb_proxy.types.proxy_ipv6_addressability


class ProxyIpAddressingConfiguration(TypedDict, closed=True):
    ipv4_addressability: (
        "capo_elb_proxy.types.proxy_ipv4_addressability.ProxyIpv4Addressability"
    )
    """The IPv4 addressability setting for the proxy."""
    ipv6_addressability: (
        "capo_elb_proxy.types.proxy_ipv6_addressability.ProxyIpv6Addressability"
    )
    """The IPv6 addressability setting for the proxy."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProxyIpAddressingConfiguration) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.proxy_ipv4_addressability

    out["ipv4Addressability"] = (
        capo_elb_proxy.types.proxy_ipv4_addressability._serialize_cbor(
            value["ipv4_addressability"]
        )
    )
    import capo_elb_proxy.types.proxy_ipv6_addressability

    out["ipv6Addressability"] = (
        capo_elb_proxy.types.proxy_ipv6_addressability._serialize_cbor(
            value["ipv6_addressability"]
        )
    )
    return out


def _deserialize_cbor(data: dict) -> ProxyIpAddressingConfiguration:
    out: ProxyIpAddressingConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ipv4Addressability") is not None:
        import capo_elb_proxy.types.proxy_ipv4_addressability

        out["ipv4_addressability"] = (
            capo_elb_proxy.types.proxy_ipv4_addressability._deserialize_cbor(
                data["ipv4Addressability"]
            )
        )
    else:
        import typing

        out["ipv4_addressability"] = typing.cast(
            "capo_elb_proxy.types.proxy_ipv4_addressability.ProxyIpv4Addressability", ""
        )
    if data.get("ipv6Addressability") is not None:
        import capo_elb_proxy.types.proxy_ipv6_addressability

        out["ipv6_addressability"] = (
            capo_elb_proxy.types.proxy_ipv6_addressability._deserialize_cbor(
                data["ipv6Addressability"]
            )
        )
    else:
        import typing

        out["ipv6_addressability"] = typing.cast(
            "capo_elb_proxy.types.proxy_ipv6_addressability.ProxyIpv6Addressability", ""
        )
    return out
