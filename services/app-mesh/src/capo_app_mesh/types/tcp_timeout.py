"""Generated from Smithy shape ``com.amazonaws.appmesh#TcpTimeout``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.duration


class TcpTimeout(TypedDict, closed=True):
    idle: NotRequired["capo_app_mesh.types.duration.Duration"]
    """<p>An object that represents an idle timeout. An idle timeout bounds the amount of time that a connection may be idle. The default value is none.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TcpTimeout) -> dict:
    out: dict = {}
    if "idle" in value:
        import capo_app_mesh.types.duration

        out["idle"] = capo_app_mesh.types.duration._serialize_json(value["idle"])
    return out


def _deserialize_json(data: dict) -> TcpTimeout:
    out: TcpTimeout = {}  # type: ignore[typeddict-item]
    if data.get("idle") is not None:
        import capo_app_mesh.types.duration

        out["idle"] = capo_app_mesh.types.duration._deserialize_json(data["idle"])
    return out
