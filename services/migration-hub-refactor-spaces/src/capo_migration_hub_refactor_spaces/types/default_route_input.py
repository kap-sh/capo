"""Generated from Smithy shape ``com.amazonaws.migrationhubrefactorspaces#DefaultRouteInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migration_hub_refactor_spaces.types.route_activation_state


class DefaultRouteInput(TypedDict, closed=True):
    activation_state: NotRequired[
        "capo_migration_hub_refactor_spaces.types.route_activation_state.RouteActivationState"
    ]
    """<p>If set to <code>ACTIVE</code>, traffic is forwarded to this route’s service after the route is created. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DefaultRouteInput) -> dict:
    out: dict = {}
    if "activation_state" in value:
        out["ActivationState"] = value["activation_state"]
    return out
