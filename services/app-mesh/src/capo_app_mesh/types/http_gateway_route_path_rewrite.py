"""Generated from Smithy shape ``com.amazonaws.appmesh#HttpGatewayRoutePathRewrite``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.http_path_exact


class HttpGatewayRoutePathRewrite(TypedDict, closed=True):
    exact: NotRequired["capo_app_mesh.types.http_path_exact.HttpPathExact"]
    """<p>The exact path to rewrite.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: HttpGatewayRoutePathRewrite) -> dict:
    out: dict = {}
    if "exact" in value:
        out["exact"] = value["exact"]
    return out


def _deserialize_json(data: dict) -> HttpGatewayRoutePathRewrite:
    out: HttpGatewayRoutePathRewrite = {}  # type: ignore[typeddict-item]
    if data.get("exact") is not None:
        out["exact"] = data["exact"]
    return out
