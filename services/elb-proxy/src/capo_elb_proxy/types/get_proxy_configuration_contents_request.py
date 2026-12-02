"""Generated from Smithy shape ``com.amazonaws.elbproxy#GetProxyConfigurationContentsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_identifier


class GetProxyConfigurationContentsRequest(TypedDict, closed=True):
    proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier"
    """The Amazon Resource Name (ARN) of the proxy."""
    include_config_file: NotRequired["bool"]
    """Indicates whether to include the configuration file contents in the response. The default is `false`."""
    include_config_archive: NotRequired["bool"]
    """Indicates whether to include the configuration archive contents in the response. The default is `false`."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetProxyConfigurationContentsRequest) -> dict:
    out: dict = {}
    out["proxyIdentifier"] = value["proxy_identifier"]
    if "include_config_file" in value:
        out["includeConfigFile"] = value["include_config_file"]
    if "include_config_archive" in value:
        out["includeConfigArchive"] = value["include_config_archive"]
    return out


def deserialize_cbor(data: dict) -> GetProxyConfigurationContentsRequest:
    out: GetProxyConfigurationContentsRequest = {}  # type: ignore[typeddict-item]
    if data.get("proxyIdentifier") is not None:
        out["proxy_identifier"] = data["proxyIdentifier"]
    else:
        out["proxy_identifier"] = ""
    if data.get("includeConfigFile") is not None:
        out["include_config_file"] = data["includeConfigFile"]
    if data.get("includeConfigArchive") is not None:
        out["include_config_archive"] = data["includeConfigArchive"]
    return out
