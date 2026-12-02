"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyVersionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_type
    import capo_elb_proxy.types.proxy_version


class ProxyVersionSummary(TypedDict, closed=True):
    type: "capo_elb_proxy.types.proxy_type.ProxyType"
    """The type of proxy."""
    version: "capo_elb_proxy.types.proxy_version.ProxyVersion"
    """The version of the proxy software, in `major.minor` format."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxyVersionSummary) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.proxy_type

    out["type"] = capo_elb_proxy.types.proxy_type.serialize_cbor(value["type"])
    out["version"] = value["version"]
    return out


def deserialize_cbor(data: dict) -> ProxyVersionSummary:
    out: ProxyVersionSummary = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_elb_proxy.types.proxy_type

        out["type"] = capo_elb_proxy.types.proxy_type.deserialize_cbor(data["type"])
    else:
        import typing

        out["type"] = typing.cast("capo_elb_proxy.types.proxy_type.ProxyType", "")
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = ""
    return out
