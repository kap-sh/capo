"""Generated from Smithy shape ``com.amazonaws.migrationhubrefactorspaces#DeleteRouteRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_migration_hub_refactor_spaces.types.application_id
    import capo_migration_hub_refactor_spaces.types.environment_id
    import capo_migration_hub_refactor_spaces.types.route_id


class DeleteRouteRequest(TypedDict, closed=True):
    environment_identifier: (
        "capo_migration_hub_refactor_spaces.types.environment_id.EnvironmentId"
    )
    """<p>The ID of the environment to delete the route from.</p>"""
    application_identifier: (
        "capo_migration_hub_refactor_spaces.types.application_id.ApplicationId"
    )
    """<p>The ID of the application to delete the route from.</p>"""
    route_identifier: "capo_migration_hub_refactor_spaces.types.route_id.RouteId"
    """<p>The ID of the route to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteRouteRequest) -> dict:
    out: dict = {}
    return out
