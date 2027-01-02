"""Generated from Smithy shape ``com.amazonaws.appmesh#GatewayRouteHostnameMatch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.exact_host_name
    import capo_app_mesh.types.suffix_hostname


class GatewayRouteHostnameMatch(TypedDict, closed=True):
    exact: NotRequired["capo_app_mesh.types.exact_host_name.ExactHostName"]
    """<p>The exact host name to match on.</p>"""
    suffix: NotRequired["capo_app_mesh.types.suffix_hostname.SuffixHostname"]
    """<p>The specified ending characters of the host name to match on.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GatewayRouteHostnameMatch) -> dict:
    out: dict = {}
    if "exact" in value:
        out["exact"] = value["exact"]
    if "suffix" in value:
        out["suffix"] = value["suffix"]
    return out


def _deserialize_json(data: dict) -> GatewayRouteHostnameMatch:
    out: GatewayRouteHostnameMatch = {}  # type: ignore[typeddict-item]
    if data.get("exact") is not None:
        out["exact"] = data["exact"]
    if data.get("suffix") is not None:
        out["suffix"] = data["suffix"]
    return out
