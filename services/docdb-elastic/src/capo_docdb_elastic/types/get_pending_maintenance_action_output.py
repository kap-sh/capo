"""Generated from Smithy shape ``com.amazonaws.docdbelastic#GetPendingMaintenanceActionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_docdb_elastic.errors import DeserializationError

if TYPE_CHECKING:
    import capo_docdb_elastic.types.resource_pending_maintenance_action


class GetPendingMaintenanceActionOutput(TypedDict, closed=True):
    resource_pending_maintenance_action: "capo_docdb_elastic.types.resource_pending_maintenance_action.ResourcePendingMaintenanceAction"
    """<p>Provides information about a pending maintenance action for a resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPendingMaintenanceActionOutput:
    out: GetPendingMaintenanceActionOutput = {}  # type: ignore[typeddict-item]
    if data.get("resourcePendingMaintenanceAction") is not None:
        import capo_docdb_elastic.types.resource_pending_maintenance_action

        out["resource_pending_maintenance_action"] = (
            capo_docdb_elastic.types.resource_pending_maintenance_action._deserialize_json(
                data["resourcePendingMaintenanceAction"]
            )
        )
    else:
        raise DeserializationError(
            "GetPendingMaintenanceActionOutput.resource_pending_maintenance_action required"
        )
    return out
