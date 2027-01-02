"""Generated from Smithy shape ``com.amazonaws.appmesh#BackendDefaults``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.client_policy


class BackendDefaults(TypedDict, closed=True):
    client_policy: NotRequired["capo_app_mesh.types.client_policy.ClientPolicy"]
    """<p>A reference to an object that represents a client policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BackendDefaults) -> dict:
    out: dict = {}
    if "client_policy" in value:
        import capo_app_mesh.types.client_policy

        out["clientPolicy"] = capo_app_mesh.types.client_policy._serialize_json(
            value["client_policy"]
        )
    return out


def _deserialize_json(data: dict) -> BackendDefaults:
    out: BackendDefaults = {}  # type: ignore[typeddict-item]
    if data.get("clientPolicy") is not None:
        import capo_app_mesh.types.client_policy

        out["client_policy"] = capo_app_mesh.types.client_policy._deserialize_json(
            data["clientPolicy"]
        )
    return out
