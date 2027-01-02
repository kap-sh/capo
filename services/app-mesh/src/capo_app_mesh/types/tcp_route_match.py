"""Generated from Smithy shape ``com.amazonaws.appmesh#TcpRouteMatch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.listener_port


class TcpRouteMatch(TypedDict, closed=True):
    port: NotRequired["capo_app_mesh.types.listener_port.ListenerPort"]
    """<p>The port number to match on.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TcpRouteMatch) -> dict:
    out: dict = {}
    if "port" in value:
        out["port"] = value["port"]
    return out


def _deserialize_json(data: dict) -> TcpRouteMatch:
    out: TcpRouteMatch = {}  # type: ignore[typeddict-item]
    if data.get("port") is not None:
        out["port"] = data["port"]
    return out
